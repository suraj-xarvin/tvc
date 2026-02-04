from typing import List, Any, Dict, Union, Callable
from threading import Thread


class CLI_transponder:
    command_sel: Dict[
        str, Union[Callable[[], str], Callable[[], str], Callable[[], str], Callable[[], str], Callable[[], str]]]
    master_command: str
    command: Dict[Any, Any]
    command_keys: List[Any]

    def __init__(self):
        self.command_set = dict()
        self.profile_ctrl = False
        self.Terminate_DAQ = False
        self.Terminate_CLI = False
        self.master_command = ''
        self.command_keys = list()
        self.arg = None
        self.client_conn = None
        self.client_address = None
        self.CLI_server = None
        self.CLI_server_state = False
        self.CLI_method_process = False
        self.DASH_Transponder = object()
        self.Dash_socket_server = object()
        self.command_sel = dict(read_status=self.read_status,
                                set=self.set,
                                get=self.get,
                                initiate_start=self.Initiate_start,
                                Terminate_DAQ=self.terminate_DAQ,
                                disconnect_me=self.disconnect_me,
                                profile_reset=self.profile_reset,
                                start_profile_ctrl=self.start_profile_ctrl,
                                )
        self.Class_keys = [
            'database_connection', 'data_log_state', 'socket_server_state', 'socket_client_state', 'profile_target',
            'chiller_ramp_rate', 'profile_dwells', 'profile_temp', 'thermocouples_channels', 'profile_reset',
            'database_query_chiller', 'database_query_sensor', 'database_chiller_table', 'database_sensor_table',
            'chiller_data', 'sensor_data', 'None']
        self.config_keys = ['port', 'cli_port', 'server_ip', 'database_name', 'database_user', 'database_pass',
                            'usb_serial_vid', 'usb_serial_pid', 'serial_number', 'connection', 'None']
        self.config_sections = ['socket_details', 'database', 'device_pirani1', 'device_pirani2', 'device_penning',
                                'device_chiller', 'device_thermocouple', 'None']

    def validate_recv_data(self):
        if type(self.command_set) is dict:
            if len(list(self.command_set.values())[0]) >= 4:
                return 'success'
            else:
                return 'short of args'
        else:
            return 'received data is not dict'

    def read_status(self):
        """
        This method will return the
        Dash socket server state: True/False
        profile current executing number: N
        Chamber temperature data: list(channels selected)
        Chiller temperature data: list(data)
        Chiller ramp rate: float
        Chiller run status: string
        :return:
        """
        d1 = f'\ndash socket server state\t: {self.DASH_Transponder.socket_server_state}'
        d2 = f'\nDAQ current dwell\t\t: {self.DASH_Transponder.current_dwell}'
        d3 = f'\nChamber temperature data\t: {self.DASH_Transponder.sensor_data}'
        d4 = f'\nChiller temperature data\t: {self.DASH_Transponder.chiller_data}'
        d5 = f'\nChiller ramp rate\t\t: {self.DASH_Transponder.chiller_ramp_rate}'
        d6 = f'\nChiller run status\t\t: {self.DASH_Transponder.chiller.run_status}'
        return {self.master_command: [d1, d2, d3, d4, d5, d6]}

    @staticmethod
    def Initiate_start():
        CLI_Transponder.main_thread_pull = True
        return 'me'

    def terminate_DAQ(self):
        if self.command_set['Terminate_DAQ'][3] is True:
            self.DASH_Transponder.LOGGER.LOG(data=f'MAIN\t: Initiating the Daq termination', Type='warn')
            self.Terminate_DAQ = True
            self.DASH_Transponder.LOGGER.LOG(data=f'MAIN\t: force stopping the data log', Type='load')
            self.DASH_Transponder.data_log = False
            self.DASH_Transponder.LOGGER.LOG(data=f'MAIN\t: setting profile control to False', Type='load')
            self.profile_ctrl = False
            self.DASH_Transponder.LOGGER.LOG(data=f'MAIN\t: Initiating the profile reset to quit the profile ctrl', Type='load')
            self.DASH_Transponder.profile_reset = True
            return {self.master_command: ['Initiated the DAQ Termination process']}

    def profile_reset(self):
        if self.command_set['profile_reset'][3] is True:
            self.DASH_Transponder.profile_ctrl = False
            self.DASH_Transponder.profile_reset = True
            return {self.master_command: [self.DASH_Transponder.profile_reset]}

    def start_profile_ctrl(self):
        if self.command_set['start_profile_ctrl'][3] is True:
            self.profile_ctrl = True
            return {self.master_command: [self.profile_ctrl]}
        else:
            self.profile_ctrl = False
            return {self.master_command: [self.profile_ctrl]}

    def set(self):
        with self.DASH_Transponder.Config.Lock:
            keys = self.command_set['set']
            group = keys[1]
            key = keys[2]
            val = keys[3]
            if group in self.config_sections:
                if key in self.config_keys:
                    self.DASH_Transponder.Config.set(str(group), str(key), str(val))
                    with open(self.DASH_Transponder.Config.file_path, 'w') as config_file:
                        self.DASH_Transponder.Config.write(config_file)
                    return {
                        self.master_command: [' | '.join(self.command_set['set'][1:3]),
                                              self.DASH_Transponder.Config.get(group, key)]}
                else:
                    return {self.master_command: [f'No key found in section{group}']}
            else:
                return {self.master_command: ['No section found in config file']}

    def get(self):
        if self.command_set is not None:
            # config attributes
            if self.command_set[self.master_command][0] == 'config':
                with self.DASH_Transponder.Config.Lock:
                    group = self.command_set['get'][1]
                    key = self.command_set['get'][2]
                    if group in self.config_sections:
                        if key in self.config_keys:
                            return {self.master_command: [' | '.join(self.command_set['get'][1:3]) + '\t:\t' + str(
                                self.DASH_Transponder.Config.get(str(group), str(key)))]}
                        else:
                            return {self.master_command: [f'No key found in section{group}']}
                    else:
                        return {self.master_command: ['No section found in config file']}

            # class attributes
            if self.command_set[self.master_command][0] == 'class':
                if self.command_set[self.master_command][2] == 'database_connection':
                    return {self.master_command: [
                        'database_connection\t:\t' + str(self.DASH_Transponder.database_is_connected)]}

                elif self.command_set[self.master_command][2] == 'data_log_state':

                    return {self.master_command: [
                        'data_log_state\t:\t' + str(self.DASH_Transponder.data_log)]}

                elif self.command_set[self.master_command][2] == 'socket_server_state':

                    return {self.master_command: [
                        'socket_server_state\t:\t' + str(self.DASH_Transponder.socket_server_state)]}

                elif self.command_set[self.master_command][2] == 'socket_client_state':

                    return {self.master_command: [
                        'socket_client_state\t:\t' + str(self.DASH_Transponder.socket_client_conn_state)]}

                elif self.command_set[self.master_command][2] == 'profile_target':

                    return {self.master_command: [
                        'profile_target\t:\t' + str(self.DASH_Transponder.prof_target)]}

                elif self.command_set[self.master_command][2] == 'chiller_ramp_rate':

                    return {self.master_command: [
                        'chiller_ramp_rate\t:\t' + str(self.DASH_Transponder.chiller_ramp_rate)]}

                elif self.command_set[self.master_command][2] == 'profile_dwells':

                    return {self.master_command: [
                        'profile_dwells\t:\t' + str(self.DASH_Transponder.prof_ctrl_dwell)]}

                elif self.command_set[self.master_command][2] == 'profile_temp':

                    return {self.master_command: [
                        'profile_temp\t:\t' + str(self.DASH_Transponder.prof_ctrl_temperature)]}

                elif self.command_set[self.master_command][2] == 'thermocouples_channels':

                    return {self.master_command: [
                        'thermocouples_channels\t:\t' + str(self.DASH_Transponder.temperature_channels)]}

                elif self.command_set[self.master_command][2] == 'profile_reset':

                    return {self.master_command: [
                        'profile_reset\t:\t' + str(self.DASH_Transponder.profile_reset)]}

                elif self.command_set[self.master_command][2] == 'database_query_chiller':
                    return {self.master_command: [
                        'database_query_chiller\t:\t' + str(self.DASH_Transponder.database_query_chiller)]}

                elif self.command_set[self.master_command][2] == 'database_query_sensor':

                    return {self.master_command: [
                        'database_query_sensor\t:\t' + str(self.DASH_Transponder.database_query_sensor)]}

                elif self.command_set[self.master_command][2] == 'database_chiller_table':

                    return {self.master_command: [
                        'database_chiller_table\t:\t' + str(self.DASH_Transponder.database_table_chiller)]}

                elif self.command_set[self.master_command][2] == 'database_sensor_table':

                    return {self.master_command: [
                        'database_sensor_table\t:\t' + str(self.DASH_Transponder.database_table_sensor)]}

                elif self.command_set[self.master_command][2] == 'chiller_data':

                    return {self.master_command: [
                        'chiller_data\t:\t' + str(self.DASH_Transponder.chiller_data)]}

                elif self.command_set[self.master_command][2] == 'sensor_data':
                    return {self.master_command: [
                        'sensor_data\t:\t' + str(self.DASH_Transponder.sensor_data)]}
                else:
                    return {self.master_command: ['No key found \n ask help for commands list']}

        else:
            return {self.master_command: ['command not received']}

    def send_data(self, data: str):
        self.client_conn.send(str(data).encode())
        return 'success'

    def recv_data(self):
        self.command_set: dict = eval(self.client_conn.recv(1024).decode())
        self.command_keys: list = list(self.command_set.keys())
        self.master_command = self.command_keys[0]

    def disconnect_me(self):
        self.client_conn.close()
        return None
