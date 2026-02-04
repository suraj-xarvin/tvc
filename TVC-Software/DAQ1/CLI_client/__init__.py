from prompt_toolkit import prompt
from prompt_toolkit.completion import Completer, Completion
from prompt_toolkit.auto_suggest import AutoSuggestFromHistory
from prompt_toolkit.history import InMemoryHistory

import time
import socket

CLI_connection_state = False

commands = ['read_status', 'set', 'get', 'get_all', 'usb_device_assign', 'usb_device_resign', 'initiate_start',
            'profile_reset', 'initiate_stop', 'start_dash_socket', 'stop_dash_socket', 'restart_dash_socket',
            'connect_me', 'start_profile_ctrl', 'disconnect_me', 'None', '--set-help', '--get-help', '--help',
            '--command', 'Terminate_DAQ']

groups_list = ['socket_details', 'database', 'device_pirani1', 'device_pirani2', 'device_penning',
               'device_chiller', 'device_thermocouple', 'None']

keys_config = ['port', 'cli_port', 'server_ip', 'database_name', 'database_user', 'database_pass', 'usb_serial_vid',
               'usb_serial_pid', 'serial_number', 'None', 'connection']

key_class = ['database_connection', 'data_log_state', 'socket_server_state',
             'socket_client_state', 'profile_target', 'chiller_ramp_rate', 'profile_dwells', 'profile_temp',
             'thermocouples_channels', 'database_query_chiller', 'database_query_sensor',
             'database_chiller_table', 'database_sensor_table', 'chiller_data', 'sensor_data', 'None']

client_socket = None
history = InMemoryHistory()


class message_completer(Completer):
    def __init__(self):
        self.message_contents = {
            'command': commands,
            'Type': ['config', 'class'],
            'group': groups_list,
            'key_config': keys_config,
            'key_class': key_class,
            'value': ['None', 'True', 'False']
        }

    def get_completions(self, document, complete_event):
        input_text = document.text_before_cursor
        input_parts = input_text.split(maxsplit=4)
        if len(input_parts) == 1:
            message_contents = self.message_contents['command']

        elif len(input_parts) == 2:
            message_contents = self.message_contents['Type']

        elif len(input_parts) == 3:
            if input_parts[1] == "config":
                message_contents = self.message_contents['group']
            else:
                message_contents = ['None']

        elif len(input_parts) == 4:
            if input_parts[1] == "config":
                message_contents = self.message_contents['key_config']
            else:
                message_contents = self.message_contents['key_class']

        elif len(input_parts) == 5:
            message_contents = self.message_contents['value']

        else:
            message_contents = []
        # Filter suggestions based on the current input

        current_input = input_parts[-1]
        filtered_suggestions = [s for s in message_contents if s.startswith(current_input)]

        # Generate completions based on filtered suggestions
        for suggestion in filtered_suggestions:
            yield Completion(suggestion, start_position=-len(current_input))


def CLI_help():
    return commands


def command_layout():
    message_layout = [
        '\nskeleton command' + '\t' * 4 + ': dict(command=["Type", "group", "key", "value"])}',
        '\nset command' + '\t' * 5 + ': dict(set=["config", "socket_details", "port", "2844"',
        '\nget command {config command}' + '\t' * 3 + ': dict(get=["config", "socket", "port", "None"])',
        '\nget command {class command}' + '\t' * 3 + ': dict(get=["class", "None","database_connection", "None")'
                                                     '\n\nother command are boolean type, only one argument inbuilt constructor will construct the data frame',
        '\nboolean command' + '\t' * 5 + ': dict(command=["None", "None", "None", "True/False"])']
    return message_layout


def set_help():
    Set_list = [
        f'\nDASH socket port ' + '\t' * 4 + '---> \ttype: config ' + '\t' * 2 + '| group: socket_details ' + '\t' * 2 + '| key: port ' + '\t' * 3 + '| value: XXXX',
        '\ncli socket port ' + '\t' * 4 + '---> \ttype: config ' + '\t' * 2 + '| group: socket_details ' + '\t' * 2 + '| key: cli_port ' + '\t' * 2 + '| value: XXXX',
        '\ndatabase IP ' + '\t' * 5 + '---> \ttype: config ' + '\t' * 2 + '| group: database ' + '\t' * 3 + '| key: sever_ip ' + '\t' * 2 + '| value: XX.XX.XX.XX',
        '\ndatabase port ' + '\t' * 5 + '---> \ttype: config ' + '\t' * 2 + '| group: database ' + '\t' * 3 + '| key: port ' + '\t' * 3 + '| value: XXXX',
        '\ndatabase name ' + '\t' * 5 + '---> \ttype: config ' + '\t' * 2 + '| group: database ' + '\t' * 3 + '| key: database_name ' + '\t' * 2 + '| value: x1x2..xn',
        '\ndatabase user ' + '\t' * 5 + '---> \ttype: config ' + '\t' * 2 + '| group: database ' + '\t' * 3 + '| key: database_user ' + '\t' * 2 + '| value: x1x2..xn',
        '\ndatabase password ' + '\t' * 4 + '---> \ttype: config ' + '\t' * 2 + '| group: database ' + '\t' * 3 + '| key: database_pass ' + '\t' * 2 + '| value: x1x2..xn',
        '\ndevice pirani1 vendor ID' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_pirani1 ' + '\t' * 2 + '| key: usb_serial_vid ' + '\t' * 2 + '| value: XXXX',
        '\ndevice pirani1 product ID ' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_pirani1 ' + '\t' * 2 + '| key: usb_serial_pid ' + '\t' * 2 + '| value: XXXX',
        '\ndevice pirani1 serial number ' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_pirani1 ' + '\t' * 2 + '| key: serial_number ' + '\t' * 2 + '| value: XXXX',
        '\ndevice pirani2 vendor ID ' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_pirani2 ' + '\t' * 2 + '| key: usb_serial_vid ' + '\t' * 2 + '| value: XXXX',
        '\ndevice pirani2 product ID' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_pirani2 ' + '\t' * 2 + '| key: usb_serial_pid ' + '\t' * 2 + '| value: XXXX',
        '\ndevice pirani2 serial number ' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_pirani2 ' + '\t' * 2 + '| key: serial_number ' + '\t' * 2 + '| value: XXXX',
        '\ndevice penning vendor ID ' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_penning ' + '\t' * 2 + '| key: usb_serial_vid ' + '\t' * 2 + '| value: XXXX',
        '\ndevice penning product ID ' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_penning ' + '\t' * 2 + '| key: usb_serial_pid ' + '\t' * 2 + '| value: XXXX',
        '\ndevice penning serial number ' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_penning ' + '\t' * 2 + '| key: serial_number ' + '\t' * 2 + '| value: XXXX',
        '\ndevice chiller vendor ID ' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_chiller ' + '\t' * 2 + '| key: usb_serial_vid ' + '\t' * 2 + '| value: XXXX',
        '\ndevice chiller product ID ' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_chiller ' + '\t' * 2 + '| key: usb_serial_pid ' + '\t' * 2 + '| value: XXXX',
        '\ndevice chiller serial number' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_chiller ' + '\t' * 2 + '| key: serial_number ' + '\t' * 2 + '| value: XXXX',
        '\ndevice thermocouples vendor ID ' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_thermocouple ' + '\t' * 2 + '| key: usb_serial_vid ' + '\t' * 2 + '| value: XXXX',
        '\ndevice thermocouples product ID ' + '\t' * 2 + '---> \ttype: config ' + '\t' * 2 + '| group: device_thermocouple ' + '\t' * 2 + '| key: usb_serial_pid ' + '\t' * 2 + '| value: XXXX',
        '\ndevice thermocouples serial number ' + '\t' * 2 + '---> \ttype: config ' + '\t' * 2 + '| group: device_thermocouple ' + '\t' * 2 + '| key: serial_number ' + '\t' * 2 + '| value: XXXX',
        '\n\nReturn Type' + '\t' * 5 + '---> \t {command: [set value / error]}']
    return Set_list


def get_help():
    Get_list = [
        f'\nDASH socket port ' + '\t' * 4 + '---> \ttype: config ' + '\t' * 2 + '| group: socket_details ' + '\t' * 2 + '| key: port ' + '\t' * 4 + '| value: None',
        '\ncli socket port ' + '\t' * 4 + '---> \ttype: config ' + '\t' * 2 + '| group: socket_details ' + '\t' * 2 + '| key: cli_port ' + '\t' * 3 + '| value: None',
        '\ndatabase IP ' + '\t' * 5 + '---> \ttype: config ' + '\t' * 2 + '| group: database ' + '\t' * 3 + '| key: sever_ip ' + '\t' * 3 + '| value: None',
        '\ndatabase port ' + '\t' * 5 + '---> \ttype: config ' + '\t' * 2 + '| group: database ' + '\t' * 3 + '| key: port ' + '\t' * 4 + '| value: None',
        '\ndatabase name ' + '\t' * 5 + '---> \ttype: config ' + '\t' * 2 + '| group: database ' + '\t' * 3 + '| key: database_name ' + '\t' * 3 + '| value: None',
        '\ndatabase user ' + '\t' * 5 + '---> \ttype: config ' + '\t' * 2 + '| group: database ' + '\t' * 3 + '| key: database_user ' + '\t' * 3 + '| value: None',
        '\ndatabase password ' + '\t' * 4 + '---> \ttype: config ' + '\t' * 2 + '| group: database ' + '\t' * 3 + '| key: database_pass ' + '\t' * 3 + '| value: None',
        '\ndevice pirani1 vendor ID' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_pirani1 ' + '\t' * 2 + '| key: usb_serial_vid ' + '\t' * 3 + '| value: None',
        '\ndevice pirani1 product ID ' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_pirani1 ' + '\t' * 2 + '| key: usb_serial_pid ' + '\t' * 3 + '| value: None',
        '\ndevice pirani1 serial number ' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_pirani1 ' + '\t' * 2 + '| key: serial_number ' + '\t' * 3 + '| value: None',
        '\ndevice pirani2 vendor ID ' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_pirani2 ' + '\t' * 2 + '| key: usb_serial_vid ' + '\t' * 3 + '| value: None',
        '\ndevice pirani2 product ID' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_pirani2 ' + '\t' * 2 + '| key: usb_serial_pid ' + '\t' * 3 + '| value: None',
        '\ndevice pirani2 serial number ' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_pirani2 ' + '\t' * 2 + '| key: serial_number ' + '\t' * 3 + '| value: None',
        '\ndevice penning vendor ID ' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_penning ' + '\t' * 2 + '| key: usb_serial_vid ' + '\t' * 3 + '| value: None',
        '\ndevice penning product ID ' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_penning ' + '\t' * 2 + '| key: usb_serial_pid ' + '\t' * 3 + '| value: None',
        '\ndevice penning serial number ' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_penning ' + '\t' * 2 + '| key: serial_number ' + '\t' * 3 + '| value: None',
        '\ndevice chiller vendor ID ' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_chiller ' + '\t' * 2 + '| key: usb_serial_vid ' + '\t' * 3 + '| value: None',
        '\ndevice chiller product ID ' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_chiller ' + '\t' * 2 + '| key: usb_serial_pid ' + '\t' * 3 + '| value: None',
        '\ndevice chiller serial number' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_chiller ' + '\t' * 2 + '| key: serial_number ' + '\t' * 3 + '| value: None',
        '\ndevice thermocouples vendor ID ' + '\t' * 3 + '---> \ttype: config ' + '\t' * 2 + '| group: device_thermocouple ' + '\t' * 2 + '| key: usb_serial_vid ' + '\t' * 3 + '| value: None',
        '\ndevice thermocouples product ID ' + '\t' * 2 + '---> \ttype: config ' + '\t' * 2 + '| group: device_thermocouple ' + '\t' * 2 + '| key: usb_serial_pid ' + '\t' * 3 + '| value: None',
        '\ndevice thermocouples serial number ' + '\t' * 2 + '---> \ttype: config ' + '\t' * 2 + '| group: device_thermocouple ' + '\t' * 2 + '| key: serial_number ' + '\t' * 3 + '| value: None',

        '\ndatabase_connection ' + '\t' * 4 + '--->\ttype: class ' + '\t' * 2 + '| group: None ' + '\t' * 4 + '| key: database_connection ' + '\t' * 2 + '| value: None',
        '\ndata_log_state ' + '\t' * 5 + '---> \ttype: class ' + '\t' * 2 + '| group: None ' + '\t' * 4 + '| key: data_log_state ' + '\t' * 3 + '| value: None',
        '\nsocket_server_state ' + '\t' * 4 + '---> \ttype: class ' + '\t' * 2 + '| group: None ' + '\t' * 4 + '| key: socket_server_state ' + '\t' * 2 + '| value: None',
        '\nsocket_client_state ' + '\t' * 4 + '---> \ttype: class ' + '\t' * 2 + '| group: None' + '\t' * 4 + '| key: socket_client_state ' + '\t' * 2 + '| value: None',
        '\nprofile_target ' + '\t' * 5 + '---> \ttype: class ' + '\t' * 2 + '| group: None ' + '\t' * 4 + '| key:  profile_target ' + '\t' * 3 + '| value: None',
        '\nchiller_ramp_rate ' + '\t' * 4 + '---> \ttype: class ' + '\t' * 2 + '| group: None ' + '\t' * 4 + '| key: chiller_ramp_rate ' + '\t' * 2 + '| value: None',
        '\nprofile_dwells ' + '\t' * 5 + '---> \ttype: class ' + '\t' * 2 + '| group: None ' + '\t' * 4 + '| key: profile_dwells ' + '\t' * 3 + '| value: None',
        '\nprofile_temp ' + '\t' * 5 + '---> \ttype: class ' + '\t' * 2 + '| group: None ' + '\t' * 4 + '| key: profile_temp ' + '\t' * 3 + '| value: None',
        '\nthermocouples_channels ' + '\t' * 4 + '---> \ttype: class ' + '\t' * 2 + '| group: None ' + '\t' * 4 + '| key: thermocouples_channels ' + '\t' * 2 + '| value: None',
        '\ndatabase_query_chiller ' + '\t' * 4 + '---> \ttype: class ' + '\t' * 2 + '| group: None ' + '\t' * 4 + '| key: database_query_chiller  ' + '\t' * 2 + '| value: None',
        '\ndatabase_query_sensor ' + '\t' * 4 + '---> \ttype: class ' + '\t' * 2 + '| group: None ' + '\t' * 4 + '| key: database_query_sensor ' + '\t' * 2 + '| value: None',
        '\ndatabase_chiller_table ' + '\t' * 4 + '---> \ttype: class ' + '\t' * 2 + '| group: None ' + '\t' * 4 + '| key: database_chiller_table ' + '\t' * 2 + '| value: None',
        '\ndatabase_sensor_table ' + '\t' * 4 + '---> \ttype: class ' + '\t' * 2 + '| group: None ' + '\t' * 4 + '| key: database_sensor_table ' + '\t' * 2 + '| value: None',
        '\nchiller_data ' + '\t' * 5 + '---> \ttype: class ' + '\t' * 2 + '| group: None ' + '\t' * 4 + '| key: chiller_data ' + '\t' * 3 + '| value: None',
        '\nsensor_data ' + '\t' * 5 + '---> \ttype: class ' + '\t' * 2 + '| group: None ' + '\t' * 4 + '| key: sensor_data ' + '\t' * 3 + '| value: None',
        '\n\nReturn Type ' + '\t' * 5 + '---> \t: {command: [value / error]}'
    ]
    return Get_list


def profile_reset():
    global client_socket
    if client_socket is not None:
        try:
            send(data={"profile_reset": [None, None, None, True]})
            data = eval(client_socket.recv(4095).decode())
            return data['profile_reset']
        except Exception as exp:
            return [str(exp)]
    else:
        return ['CLI connection not found']


def start_dash_socket():
    global client_socket
    if client_socket is not None:
        try:
            send(data={"start_dash_socket": [None, None, None, True]})
            data = eval(client_socket.recv(4095).decode())
            return data['start_dash_socket']
        except Exception as exp:
            return [str(exp)]
    else:
        return ['CLI connection not found']


def usb_device_assign():
    global client_socket
    if client_socket is not None:
        try:
            send(data={"usb_device_assign": [None, None, None, True]})
            data = eval(client_socket.recv(4095).decode())
            return data['usb_device_assign']

        except Exception as exp:
            return [str(exp)]
    else:
        return ['CLI connection not found']


def usb_device_resign():
    global client_socket
    if client_socket is not None:
        try:
            send(data={"usb_device_resign": [None, None, None, True]})
            data = eval(client_socket.recv(4095).decode())
            return data['usb_device_resign']
        except Exception as exp:
            return [str(exp)]
    else:
        return ['CLI connection not found']


def read_status():
    global client_socket
    if client_socket is not None:
        try:
            send(data={"read_status": [None, None, None, True]})
            data = eval(client_socket.recv(4095).decode())
            return data['read_status']
        except Exception as exp:
            return [str(exp)]
    else:
        return ['CLI connection not found']


def start_profile_ctrl():
    global client_socket
    if client_socket is not None:
        try:
            send(data={"start_profile_ctrl": [None, None, None, True]})
            data = eval(client_socket.recv(4095).decode())
            return data['start_profile_ctrl']

        except Exception as exp:
            return [str(exp)]
    else:
        return ['CLI connection not found']


def stop_dash_socket():
    global client_socket
    if client_socket is not None:
        try:
            send(data={"stop_dash_socket": [None, None, None, True]})
            data = eval(client_socket.recv(4095).decode())
            return data['stop_dash_socket']
        except Exception as exp:
            return [str(exp)]
    else:
        return ['CLI connection not found']


def restart_dash_socket():
    global client_socket
    if client_socket is not None:
        try:
            send(data={"restart_dash_socket": [None, None, None, True]})
            data = eval(client_socket.recv(4095).decode())
            return data['restart_dash_socket']
        except Exception as exp:
            return [str(exp)]
    else:
        return ['CLI connection not found']


def Terminate_DAQ():
    global client_socket
    if client_socket is not None:
        try:
            send(data={"Terminate_DAQ": [None, None, None, True]})
            data = eval(client_socket.recv(4095).decode())
            return data['Terminate_DAQ']
        except Exception as exp:
            return [str(exp)]
    else:
        return ['CLI connection not found']


def connect_me():
    host = '10.10.5.59'  # check before start the client connection
    port = 7618  # This port and has to be allowed in the server side to accept connection LAN
    global client_socket
    if client_socket is None:
        try:
            client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client_socket.connect((host, port))
            send(data={"connection": [None, None, None, True]})
            data = eval(client_socket.recv(4095).decode())
            return data['connection']
        except Exception as exp:
            return [str(exp)]
    else:
        return ['Connection already exists']


def disconnect_me():
    global client_socket
    if client_socket is not None:
        try:
            send(data={"connection": [None, None, None, False]})
            data = eval(client_socket.recv(4095).decode())
            client_socket.close()
            client_socket = None
            return data['connection']
        except Exception as exp:
            client_socket.close()
            client_socket = None
            return [str(exp)]
    else:
        return ['CLI connection not found']


def send(data):
    if client_socket is not None:
        client_socket.send(str(data).encode())
        return 'success'
    else:
        return 'No client connection found'


def recv():
    if client_socket is not None:
        data = eval(client_socket.recv(2048).decode())
        return data


if __name__ == '__main__':
    # global client_socket
    # try:
    #     client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # except Exception as error:
    #     print(error)
    #     client_socket = None
    #     pass

    while True:
        try:
            # Prompt the user for input
            user_input = prompt('>>> ', completer=message_completer(), auto_suggest=AutoSuggestFromHistory(),
                                history=history)

            # Split the input into command and arguments
            args = user_input.split()

            # Execute the corresponding command
            if len(args) >= 5:
                try:
                    message = {args[0]: args[1:]}
                    feed = send(data=message)  # client send
                    if feed == 'success':
                        output = recv()[args[0]]  # client recv
                    else:
                        output = [feed]
                except Exception as error:
                    output = [str(error)]
            else:
                if args[0] == '--help':
                    output = ['\n$ -->\t' + '\n$ -->\t'.join(CLI_help())]
                elif args[0] == 'start_profile_ctrl':
                    output = start_profile_ctrl()
                elif args[0] == 'profile_reset':
                    output = profile_reset()
                elif args[0] == 'Terminate_DAQ':
                    output = Terminate_DAQ()
                elif args[0] == '--get-help':
                    output = get_help()
                elif args[0] == '--set-help':
                    output = set_help()
                elif args[0] == '--command':
                    output = command_layout()
                elif args[0] == 'connect_me':
                    output = connect_me()
                elif args[0] == 'disconnect_me':
                    output = disconnect_me()
                elif args[0] == 'start_dash_socket':
                    output = start_dash_socket()
                elif args[0] == 'stop_dash_socket':
                    output = stop_dash_socket()
                elif args[0] == 'restart_dash_socket':
                    output = restart_dash_socket()
                elif args[0] == 'usb_device_assign':
                    output = usb_device_assign()
                elif args[0] == 'usb_device_resign':
                    output = usb_device_resign()
                elif args[0] == 'read_status':
                    output = read_status()
                else:
                    output = ['commands are not satisfied' + '\n$ -->\t' + '\n$ -->\t'.join(CLI_help())]
                # Display the command output
            print('#DAQ CLI:\t\n')
            for item in output:
                print(item)
            print('\n\n')
        except KeyboardInterrupt:
            break  # Exit the loop on Ctrl+C
