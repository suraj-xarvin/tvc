import socket
import threading
import time
from threading import Thread

client_socket = None
server_socket = None
server_state = False
client_state = False


def __start_server(LOGGER: object, config: object):
    global server_state, server_socket, client_socket, client_state
    """

    :rtype: object
    """

    LOGGER.LOG(data='-_', Type='line')  # ---> Log
    LOGGER.LOG(data='starting the socket server', Type='U_text')  # ---> Log
    LOGGER.LOG(data='socket\t: scanning  config file.....', Type='load')  # ---> Log
    LOGGER.LOG(data='socket\t: getting the ip address and port number.....', Type='load')  # ---> Log
    try:
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        with config.Lock:
            config.set('socket_details', 'server_state', 'True')
            with open(config.file_path, 'w') as config_file:
                config.write(config_file)
        server_socket.bind((config.get('socket_details', 'server_ip'), eval(config.get('socket_details', 'port'))))
        server_socket.listen(1)
        server_socket.settimeout(10)
        server_state = True
        LOGGER.LOG(
            data=f"socket\t: socket server started on {config.get('socket_details', 'server_ip')}:\t{config.get('socket_details', 'port')}",
            Type='info')  # ---> Log
        return 'success'
    except (Exception, socket.error) as error:
        server_socket = None
        client_socket = None
        server_state = False
        client_state = False
        LOGGER.LOG(data=f"socket\t: {str(error)}", Type='danger')  # ---> Log
        with config.Lock:
            config.set('socket_details', 'server_state', 'False')
            config.set('socket_details', 'client_connection', 'False')
            with open(config.file_path, 'w') as config_file:
                config.write(config_file)
        return None


def __listen_client(LOGGER: object, config: object):
    global client_socket, client_state, server_socket, server_state
    while True:
        if eval(config.get('socket_details', 'server_state')):
            try:
                LOGGER.LOG(data=f"socket\t: Waiting for the incoming connections set time out is 10 s", Type='load')  # ---> Log
                client_socket, client_address = server_socket.accept()
                with config.Lock:
                    config.set('socket_details', 'client_connection', 'True')
                    with open(config.file_path, 'w') as config_file:
                        config.write(config_file)
                LOGGER.LOG(data=f"socket\t: Client ip address:\t \033[4m{client_address}\033[0m", Type='info')  # ---> Log
                LOGGER.LOG(data=f"socket\t: Socket server is ready to receive the data from client",
                           Type='info')  # ---> Log
                client_state = True
                return client_socket
            except (socket.error, socket.timeout, Exception) as error:
                with config.Lock:
                    config.set('socket_details', 'client_connection', 'False')
                    with open(config.file_path, 'w') as config_file:
                        config.write(config_file)
                LOGGER.LOG(data=f"socket\t: {error}", Type='danger')  # ---> Log
        else:
            server_state = False
            if server_socket is not None:
                server_socket.close()
                LOGGER.LOG(data='socket\t: server socket close', Type='info')  # ---> Log
                server_socket = None
            LOGGER.LOG(data=f"socket\t: server state has changed to False quiting the server mode",
                       Type='danger')  # ---> Log
            return client_socket


def __close_server(LOGGER: object, config: object):
    global client_state, client_socket, server_socket
    LOGGER.LOG(data='-_', Type='line')  # ---> Log
    LOGGER.LOG(data='closing the socket server', Type='U_text')  # ---> Log
    with config.Lock:
        config.set('socket_details', 'server_state', 'False')
        config.set('socket_details', 'server_restart_state', 'False')
        config.set('socket_details', 'client_connection', 'False')
        with open(config.file_path, 'w') as config_file:
            config.write(config_file)
    LOGGER.LOG(data='socket\t: requesting the server to close', Type='info')  # ---> Log
    try:
        client_state = False
        if client_socket is not None:
            try:
                __socket_shut_RDWR(LOGGER=LOGGER)
            except (socket.error, Exception) as error:
                LOGGER.LOG(data=f'socket\t: {error}', Type='danger')  # ---> Log
            client_socket.close()
            LOGGER.LOG(data='socket\t: client connection close', Type='info')  # ---> Log
            client_socket = None
        c = 0
        LOGGER.LOG(data=f'socket\t: waiting 40 sec for the socket port to close......', Type='info')  # ---> Log
        while True:
            c = c + 1
            if c == 40:
                break
            LOGGER.LOG(data=f'socket\t: waiting {c} sec ', Type='load')  # ---> Log
        return 'success'
    except Exception as error:
        LOGGER.LOG(data=f'socket\t: {error}', Type='danger')  # ---> Log
        return None


def __server_restart(LOGGER: object, config: object):
    if eval(config.get('socket_details', 'client_connection')) is True or eval(
            config.get('socket_details', 'server_state')) is True:
        while True:
            if eval(config.get('socket_details', 'server_state')) is False:
                LOGGER.LOG(data=f'socket\t: waiting 10 sec for socket_server thread to start', Type='load')  # ---> Log
                c = 0
                while True:
                    c = c + 1
                    if c == 10:
                        break
                    LOGGER.LOG(data=f'socket\t: waiting {c} sec ', Type='load')  # ---> Log
                if client_socket is None:
                    try:
                        __start_server(LOGGER, config)
                    except Exception as error:
                        LOGGER.LOG(data=f'socket\t: {error}', Type='danger')  # ---> Log
                else:
                    return client_socket
            else:
                if eval(config.get('socket_details', 'server_state')) is True:
                    break
        return None
    else:
        LOGGER.LOG(data=f'socket\t: Socket server not yet started', Type='danger')  # ---> Log
        return None


def __socket_shut_RDWR(LOGGER: object):
    LOGGER.LOG(data='socket\t: Initiating the client_connection shutdown for read / write operation',
               Type='load')  # ---> Log
    if client_socket is None:
        LOGGER.LOG(data='socket\t: No client_connection object found',
                   Type='danger')  # ---> Log
    else:
        client_socket.shutdown(socket.SHUT_RDWR)
    return None


def __socket_shut_RD(LOGGER: object):
    LOGGER.LOG(data='socket\t: Initiating the client_connection shutdown for read / write operation',
               Type='warn')  # ---> Log
    if client_socket is None:
        LOGGER.LOG(data='socket\t: No client_connection object found', Type='danger')  # ---> Log
    else:
        client_socket.shutdown(socket.SHUT_RD)
    return None
