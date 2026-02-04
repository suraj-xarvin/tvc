import socket
import time
from typing import List, Any
import psycopg2


class Transponder:
    """
    This transponder will hold the all temporary variables and methods to receive, send messages to the client.
    All the variables can be reset via CLI and start the new project, or overwrite the variable state between a process
    taking your own risk.
    
    Implementation of sofatware check for chiller : current is Hardware check based on chiller input: two level max min checks.
    """
    temperature_channels: List[Any]
    prof_ctrl_temperature: List[Any]
    prof_ctrl_dwell: List[Any]

    def __init__(self):
        self.socket_recv_data = dict()
        self.socket_recv_data_size = 3072
        self.socket_send_data = dict()
        self.socket_client_conn = object()
        self.LOGGER = object()
        self.Config = object()
        self.chiller = object()
        self.gauges = object()
        self.thermocouples = object()
        self.database_connection = object()
        self.database_cursor = object()
        """
        Sock_T_commands attribute is a responder dictionary it  will guide the process to respective method after 
        socket recv method gets command from host.
        """
        self.socket_command_sel = dict(
            daq_settings=self.DAQ_settings,
            database_connect=self.connect_database,
            database_disconnect=self.disconnect_database,
            load_chiller_settings=self.load_chiller_settings,
            write_chiller_settings=self.write_chiller_settings,
            chiller=self.chiller_run,
            check_chiller_limits=self.read_chiller,
            data_log=self.Data_log,
        )
        self.start_time = 0
        self.stop_time = 0
        self.execution_time = 0
        self.wait_time = 0.001  # command update rate 6 seconds

        """
        Below variables are DAQ controls variables
        """
        self.profile_ctrl_pre_check = False
        self.database_is_connected = False
        self.database_disconnected_time = ''
        self.database_disconnected_time_state = False
        self.data_log = False
        self.socket_server_state = False
        self.socket_client_conn_state = False
        self.chiller_start_temp = 30
        self.prof_target = False
        self.chiller_ramp_rate = 0.1
        self.prof_ctrl_temperature = list()
        self.prof_ctrl_dwell = list()
        self.current_dwell = int()
        self.temperature_channels = list()
        self.profile_reset = False
        self.profile_change = False

        """
        database variables 
        """
        self.database_query_chiller = str()
        self.database_query_sensor = str()
        self.database_table_chiller = str()
        self.database_table_sensor = str()
        self.chiller_data = list()
        self.sensor_data = None

    def Data_log(self):
        try:
            if self.socket_recv_data['data_log'] is False:
                self.data_log = False
                self.LOGGER.LOG(data=f'socket\t: data log stopped.', Type='info')  # ---> Log
                return {'feed': 'data log stopped'}
            if self.socket_recv_data['data_log'] is True:
                self.data_log = True
                self.LOGGER.LOG(data=f'socket\t: data log started.', Type='info')  # ---> Log
                return {'feed': 'data log started'}
        except Exception as error:
            self.LOGGER.LOG(data=f"socket\t:{error}", Type='danger')  # ---> Log
            return {'error': str(error)}

    def socket_recv(self):
        """
        Method will receive the command from the host.
        :return: String, success message associated with respective methods, or if Exception sends exception string.
        """
        try:
            self.socket_recv_data = eval(self.socket_client_conn.recv(self.socket_recv_data_size).decode())
            self.LOGGER.LOG(data=f'socket\t: received data:\t {self.socket_recv_data}.', Type='info')  # ---> Log
            return self.socket_recv_data
        except Exception as error:
            self.LOGGER.LOG(data=f"socket\t:{error}", Type='danger')  # ---> Log

    def socket_send(self, data: str):
        """
        :param data: message contains of return strings will be encoded to binaries and sent to host.
        :return: 'success' or exception to instance print.
        """
        try:
            self.socket_client_conn.send(str(data).encode())
            self.LOGGER.LOG(data=f'socket\t: sent data:\t {data}.', Type='info')  # ---> Log
            return 'success'
        except Exception as error:
            self.LOGGER.LOG(data=f"socket\t:{error}", Type='danger')  # ---> Log
            return None

    def socket_disconnect(self):
        """
        Method will disconnect the socket from existing connection.
        :return: String, Says Disconnected to host.
        """
        self.socket_send(data={'feed': 'Disconnected'})
        self.socket_client_conn_state = False
        time.sleep(2)
        self.socket_client_conn.close()
        self.LOGGER.LOG(data=f'socket\t: client connection closed successfully.', Type='info')  # ---> Log

    def wait_timer(self):
        """
            Method calculates the amount of time needs to be waited by thread based on wait_time provide to it
            :return: sleep time
            """
        self.execution_time = self.stop_time - self.start_time
        self.LOGGER.LOG(data=f'MAIN\t: current iteration executed time:\t {self.execution_time}.',
                        Type='info')  # ---> Log
        Time = self.wait_time - self.execution_time
        time.sleep(max(0, Time))
        return Time

    def DAQ_settings(self):
        """
        Method accepts the all settings which Sock_T_transponder should follow
        :return: string, success message associated with respective methods, or if Exception sends exception string.
        """
        try:
            c = 0
            if self.data_log is True:
                self.profile_change = True
                self.data_log = False
                c = 1
                self.LOGGER.LOG(data=f"socket\t:  data log has stopped to update the settings", Type='warn')  # ---> Log
            self.temperature_channels = self.socket_recv_data['daq_settings']
            self.database_table_chiller = self.socket_recv_data['chiller_db_name']
            self.database_table_sensor = self.socket_recv_data['daq_db_name']
            self.prof_ctrl_temperature: list = self.socket_recv_data['profile_temp_data']
            self.prof_ctrl_dwell = self.socket_recv_data['dwell_data']
            self.chiller_ramp_rate = self.socket_recv_data['ramp_rate']
            name = list()
            value = list()
            for val in self.temperature_channels:
                name.extend([val + '_d', val + '_k'])
                value.extend(['%s,%s'])
            self.database_query_sensor = f"""
            INSERT INTO {self.database_table_sensor}(p1_mbar, p1_torr,p2_mbar, p2_torr, p3_mbar, p3_torr, date_time, {','.join(name)}, set_temp, cur_temp, chiller_ext, chiller_run) VALUES (%s, %s,  %s, %s, %s, %s, %s, {','.join(value)}, %s, %s, %s, %s)"""
            self.database_query_chiller = f"""
            INSERT INTO {self.database_table_chiller}(date_time, set_temperature, current_temperature) VALUES(%s, %s, %s) """
            self.LOGGER.LOG(data=f"socket\t:  settings has been successfully updated", Type='info')  # ---> Log
            if c == 1:
                self.data_log = True
                self.LOGGER.LOG(data=f"socket\t:  data log has started", Type='warn')  # ---> Log
            return {'feed': 'DAQ settings loaded successfully'}
        except Exception as error:
            self.LOGGER.LOG(data=f"socket\t: {error}", Type='danger')  # ---> Log
            return {'error': str(error)}

    def connect_database(self):
        """
        Method will create the database instance, on which credentials have been provided to it.
        :return: No return
        """
        self.LOGGER.LOG(data=f"socket\t: checking the database connection state using config file",
                        Type='info')  # ---> Log
        if self.database_is_connected is False:
            try:
                self.database_connection = psycopg2.connect(database=self.Config.get('database', 'database_name'),
                                                            user=self.Config.get('database', 'database_user'),
                                                            password=self.Config.get('database', 'database_pass'),
                                                            host=self.Config.get('database', 'server_ip'),
                                                            port=self.Config.get('database', 'port'))
                self.database_cursor = self.database_connection.cursor()
                self.database_is_connected = True
                with self.Config.Lock:
                    self.Config.set('database', 'connection', 'True')
                    with open(self.Config.file_path, 'w') as config_file:
                        self.Config.write(config_file)
                    self.LOGGER.LOG(data=f"socket\t: successfully created the database object conn||cursor",
                                    Type='info')  # ---> Log
                return {'feed': 'database connected successfully'}
            except Exception as error:
                self.database_is_connected = False
                self.Config.set('database', 'connection', 'False')
                with open(self.Config.file_path, 'w') as config_file:
                    self.Config.write(config_file)
                self.LOGGER.LOG(data=f"socket\t: {error}", Type='danger')  # ---> Log
                return {'feed': str(error)}
        else:
            return {'feed': 'database connected well before'}

    def disconnect_database(self):
        """
        Method will disconnect the database instance if it is created
        :return: no return.
        """
        self.LOGGER.LOG(data=f"socket\t: checking the database connection state using config file",
                        Type='info')  # ---> Log
        try:
            if self.database_is_connected is True:
                self.database_cursor.close()
                self.database_connection.close()
                self.database_is_connected = False
                with self.Config.Lock:
                    self.Config.set('database', 'connection', 'False')
                    with open(self.Config.file_path, 'w') as config_file:
                        self.Config.write(config_file)
                self.LOGGER.LOG(data=f"socket\t: database connection successfully closed", Type='info')  # ---> Log
                return {'feed': 'Database disconnected'}
            else:
                self.LOGGER.LOG(data=f"socket\t: database default closed", Type='info')  # ---> Log
                self.database_is_connected = False
                with self.Config.Lock:
                    self.Config.set('database', 'connection', 'False')
                    with open(self.Config.file_path, 'w') as config_file:
                        self.Config.write(config_file)
                return {'feed': 'Database disconnected by default'}
        except Exception as error:
            self.LOGGER.LOG(data=f"socket\t: {error}", Type='danger')  # ---> Log
            return {'feed': str(error)}

    def load_chiller_settings(self):
        """
            Method will store the chiller initial settings provide from host
            :return: no return.
        """
        try:
            with self.Config.Lock:
                self.Config.set('device_chiller', 'initial_temperature',
                                f'{self.socket_recv_data["load_chiller_settings"]["start_temp"]}')
                self.LOGGER.LOG(data=f"loaded the initial conditions of chiller device to config file",
                                Type='info')  # ---> Log
                with open(self.Config.file_path, 'w') as config_file:
                    self.Config.write(config_file)
                return {'feed': 'chiller settings load successfully'}
        except Exception as error:
            self.LOGGER.LOG(data=f"socket\t:{error}", Type='danger')  # ---> Log
            return {'feed': str(error)}

    def write_chiller_settings(self):
        """
        Method will communicate to the chiller abstraction layer and writes the chiller setting to machine which are
        already stored in load_chiller_settings method.
        :return: No return.
        """
        try:
            self.LOGGER.LOG(data=f"socket\t: checking the chiller connection state using config file",
                            Type='info')  # ---> Log
            with self.Config.Lock:
                if eval(self.Config.get('device_chiller', 'connection')) is True:
                    if self.socket_recv_data['write_chiller_settings'] is True:
                        temp_in = float(self.Config.get('device_chiller', 'initial_temperature'))
                        temp_fi = (0.000011 * pow(temp_in, 3)) + (-0.002354 * pow(temp_in, 2)) + (1.403992 * temp_in)  -8.300359 # Co-effeicients
                        feed = self.chiller.ramp_chiller(round(temp_fi, 2))
                        self.LOGGER.LOG(data=f"{feed}", Type='info')  # ---> Log
                        return {'feed': str(feed)}
                    else:
                        return {'feed': 'Received write permission is not True'}
                else:
                    self.LOGGER.LOG(data=f"socket\t: connection state found false", Type='danger')  # ---> Log
                    return {'feed': 'connection state found false'}
        except Exception as error:
            self.LOGGER.LOG(data=f"socket\t: {error}", Type='danger')  # ---> Log
            return {'feed': str(error)}

    def read_chiller(self):
        try:
            self.LOGGER.LOG(data=f"socket\t: checking the chiller connection state using config file",
                            Type='info')  # ---> Log
            with self.Config.Lock:
                if eval(self.Config.get('device_chiller', 'connection')) is True:
                    if self.socket_recv_data['check_chiller_limits'] is True:
                        try:
                            feed = self.chiller.read_limits()
                        except Exception as error:
                            feed = ['nan', 'nan']
                            self.LOGGER.LOG(data=f"socket\t:{error}", Type='danger')  # ---> Log
                        try:
                            feed1 = [self.chiller.Int()]
                        except Exception as error:
                            feed1 = ['nan']
                            self.LOGGER.LOG(data=f"socket\t:{error}", Type='danger')  # ---> Log

                        self.LOGGER.LOG(data=f"socket\t: read_chiller --> {feed + feed1}", Type='info')  # ---> Log
                        return {'feed': feed + feed1}
                    else:
                        return {'feed': 'chiller read limits exception'}
                else:
                    self.LOGGER.LOG(data=f"socket\t: connection state found false", Type='danger')  # ---> Log
                    return {'feed': 'connection state found false'}
        except Exception as error:
            self.LOGGER.LOG(data=f"socket\t:{error}", Type='danger')  # ---> Log
            return {'feed': str(error)}

    def chiller_run(self):
        try:
            self.LOGGER.LOG(data=f"socket\t: checking the chiller connection state using config file",
                            Type='info')  # ---> Log
            with self.Config.Lock:
                if eval(self.Config.get('device_chiller', 'connection')) is True:
                    state = self.socket_recv_data['chiller']
                    if state == 'OFF':
                        feed = self.chiller.chiller_run('OFF')
                        self.LOGGER.LOG(data=f"socket\t: chiller_state :{feed}", Type='info')  # ---> Log
                        return {'feed': feed}
                    if state == 'ON':
                        feed = self.chiller.chiller_run('ON')
                        self.LOGGER.LOG(data=f"socket\t: chiller_state :{feed}", Type='info')  # ---> Log
                        return {'feed': feed}
                else:
                    self.LOGGER.LOG(data=f"socket\t: connection state found false", Type='danger')  # ---> Log
                    return {'feed': 'connection state found false'}
        except Exception as error:
            self.LOGGER.LOG(data=f"socket\t:{error}", Type='danger')  # ---> Log
            return {'feed': str(error)}
