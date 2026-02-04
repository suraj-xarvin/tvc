import socket
import time

HOST = "10.10.5.12"  # Standard loopback interface address (localhost)
PORT = 2844

while True:
    try:
        conn = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        conn.connect((HOST, PORT))
        while True:
            data = str(input('enter the the command')).encode()
            conn.send(data)
            print('sent successfully')
    except Exception as error:
        print(error)
        time.sleep(10)
        continue

"""
    while True:
                    if eval(config.get('socket_details', 'client_connection')):
                        if action_type == 'send':
                            try:
                                if send_data:
                                    client_socket.send(str(send_data).encode())
                                    LOGGER.LOG(data=f"Socket server sent the {send_data} to client",
                                               Type='info')  # ---> Log
                                    send_data = ''
                            except socket.error as error:
                                LOGGER.LOG(data=f"{error}", Type='danger')  # ---> Log
                            continue
                        if action_type == 'recv':
                            try:
                                recv_data = eval(client_socket.recv(2048).decode())
                                print(recv_data)
                                if recv_data:
                                    LOGGER.LOG(data=f"Socket server received the {recv_data} ", Type='info')  # ---> Log
                            except (socket.error, Exception) as error:
                                LOGGER.LOG(data=str(error), Type='danger')  # ---> Log
                    else:
                        try:
                            LOGGER.LOG(data=f"closing client connection......", Type='load')  # ---> Log
                            client_socket.close()
                            LOGGER.LOG(data=f"client has disconnected ......",
                                       Type='danger')  # ---> Log
                            client_socket = None
                            break
                        except socket.error as error:
                            LOGGER.LOG(data=f"{error}", Type='danger')  # ---> Log
                            client_socket = None
                            break
"""
