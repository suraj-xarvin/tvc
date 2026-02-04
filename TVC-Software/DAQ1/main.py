import socket
import configparser
import math
import base64
import threading
import time
import subprocess

import psycopg2
import serial
import datetime as dt
import minimalmodbus

from logging_display import Print
import USB_port_identifier
import socket_server
from lan_transponder import Transponder
from CLI_server import CLI_transponder
from device_chiller import Chiller
from device_thermocouples import Thermocouples
from device_pressure_gauges import gauges

# Create the Dash Transponder instance
DASH_transponder = Transponder()

# Add the Print[print + log] module to LOGGER attribute of Dash Transponder
DASH_transponder.LOGGER = Print()

# Add the config module to Config attribute of Dash Transponder
DASH_transponder.Config = configparser.ConfigParser()
DASH_transponder.Config.file_path = "configurations/daq_configurations.ini"  # path to the config file from ./
DASH_transponder.Config.read(DASH_transponder.Config.file_path)  # reading the .ini file
DASH_transponder.Config.Lock = threading.RLock()  # adding the thread lock for safe mechanism of read and write
# create a chiller instance
DASH_transponder.chiller = Chiller()
# create a gauges instance
DASH_transponder.gauges = gauges()
# create a Thermocouple instance
DASH_transponder.thermocouples = Thermocouples()

# Create a CLI Transponder object
CLI_Transponder = CLI_transponder()
CLI_Transponder.DASH_Transponder = DASH_transponder  # assigning the Dash transponder object to the Attribute can have access to state variables


# -----------------------------USB RESIGN-------------------------------------------------------------------------------
def USB_resign():
    """

     chiller: chiller instances to resign the port and serial object
     gauges: gauges instances to resign the port and serial object
     thermo_couples: thermo_couples instances to resign the port and serial object
    :return: None

    calling function --> USB_assign()
    """
    DASH_transponder.LOGGER.LOG(data='-_', Type='line')  # ---> Log
    DASH_transponder.LOGGER.LOG(data='USB port resign begin', Type='U_text')  # ---> Log
    DASH_transponder.LOGGER.LOG(data=f'CLI\t: checking the device path and connection state from config file',
                                Type='load')
    with DASH_transponder.Config.Lock:
        device_con = [eval(DASH_transponder.Config.get('device_chiller', 'connection')),
                      eval(DASH_transponder.Config.get('device_pirani1', 'connection')),
                      eval(DASH_transponder.Config.get('device_pirani2', 'connection')),
                      eval(DASH_transponder.Config.get('device_penning', 'connection')),
                      eval(DASH_transponder.Config.get('device_thermocouple', 'connection'))]

    # -----------------------------Device chiller close-----------------------------------------------------------------

    DASH_transponder.LOGGER.LOG(data=f'CLI\t: read all the properties', Type='info')
    DASH_transponder.LOGGER.LOG(data=f'CLI\t: checking the device chiller', Type='load')
    port = DASH_transponder.Config.get('USB_serial_ports', 'chiller_usb_device')
    DASH_transponder.LOGGER.LOG(data=f'CLI\t: USB PORT: {port}', Type='info')
    with DASH_transponder.Config.Lock:
        DASH_transponder.Config.set('device_chiller', 'connection', 'False')
        with open(DASH_transponder.Config.file_path, 'w') as config_file:
            DASH_transponder.Config.write(config_file)
    if len(port) != 0:
        if device_con[0] is True:
            try:
                DASH_transponder.chiller.con.close()
                DASH_transponder.chiller.con = None
                DASH_transponder.LOGGER.LOG(data=f'CLI\t: closed serial object successfully', Type='info')
            except (serial.SerialException, Exception) as error:
                DASH_transponder.LOGGER.LOG(data=f'CLI\t: {error}', Type='danger')
        else:
            DASH_transponder.LOGGER.LOG(data=f'CLI\t: Connection does not exists', Type='info')
    else:
        DASH_transponder.LOGGER.LOG(data=f'CLI\t: No device found ', Type='danger')

    # --------------------------Device pirani1 close--------------------------------------------------------------------

    DASH_transponder.LOGGER.LOG(data=f'CLI\t: checking the device pirani1', Type='load')
    port = DASH_transponder.Config.get('USB_serial_ports', 'pirani1_usb_device')
    DASH_transponder.LOGGER.LOG(data=f'CLI\t: USB PORT: {port}', Type='info')
    with DASH_transponder.Config.Lock:
        DASH_transponder.Config.set('device_pirani1', 'connection', 'False')
        with open(DASH_transponder.Config.file_path, 'w') as config_file:
            DASH_transponder.Config.write(config_file)
    if len(port) != 0:
        if device_con[1] is True:
            try:
                DASH_transponder.gauges.pirani1_con.close()
                DASH_transponder.gauges.pirani1_con = None
                DASH_transponder.LOGGER.LOG(data=f'CLI\t: closed serial object successfully', Type='info')
            except (serial.SerialException, Exception) as error:
                DASH_transponder.LOGGER.LOG(data=f'CLI\t: {error}', Type='danger')
        else:
            DASH_transponder.LOGGER.LOG(data=f'CLI\t: Connection does not exists', Type='info')
    else:
        DASH_transponder.LOGGER.LOG(data=f'CLI\t: No device found', Type='danger')

    # ---------------------------Device pirani2 close-------------------------------------------------------------------

    DASH_transponder.LOGGER.LOG(data=f'CLI\t: checking the device pirani2', Type='load')
    port = DASH_transponder.Config.get('USB_serial_ports', 'pirani2_usb_device')
    DASH_transponder.LOGGER.LOG(data=f'CLI\t: USB PORT: {port}', Type='info')
    with DASH_transponder.Config.Lock:
        DASH_transponder.Config.set('device_pirani2', 'connection', 'False')
        with open(DASH_transponder.Config.file_path, 'w') as config_file:
            DASH_transponder.Config.write(config_file)
    if len(port) != 0:
        if device_con[2] is True:
            try:
                DASH_transponder.gauges.pirani2_con.close()
                DASH_transponder.gauges.pirani2_con = None
                DASH_transponder.LOGGER.LOG(data=f'CLI\t: closed serial object successfully', Type='info')
            except (serial.SerialException, Exception) as error:
                DASH_transponder.LOGGER.LOG(data=f'CLI\t: {error}', Type='danger')
        else:
            DASH_transponder.LOGGER.LOG(data=f'CLI\t: Connection does not  exists', Type='info')
    else:
        DASH_transponder.LOGGER.LOG(data=f'CLI\t: No device found', Type='danger')

    # ----------------------------Device penning close------------------------------------------------------------------

    DASH_transponder.LOGGER.LOG(data=f'CLI\t: checking the device penning', Type='load')
    port = DASH_transponder.Config.get('USB_serial_ports', 'penning_usb_device')
    DASH_transponder.LOGGER.LOG(data=f'CLI\t: USB PORT: {port}', Type='info')
    with DASH_transponder.Config.Lock:
        DASH_transponder.Config.set('device_penning', 'connection', 'False')
        with open(DASH_transponder.Config.file_path, 'w') as config_file:
            DASH_transponder.Config.write(config_file)
    if len(port) != 0:
        if device_con[3] is True:
            try:
                DASH_transponder.gauges.penning_con.close()
                DASH_transponder.gauges.penning_con = None
                DASH_transponder.LOGGER.LOG(data=f'CLI\t: closed serial object successfully', Type='info')
            except (serial.SerialException, Exception) as error:
                DASH_transponder.LOGGER.LOG(data=f'CLI\t: {error}', Type='danger')
        else:
            DASH_transponder.LOGGER.LOG(data=f'CLI\t: Connection does not exists', Type='info')
    else:
        DASH_transponder.LOGGER.LOG(data=f'CLI\t: No device found ', Type='danger')

    # -------------------------Device thermocouple closing--------------------------------------------------------------

    DASH_transponder.LOGGER.LOG(data=f'CLI\t: checking the device thermocouple', Type='load')
    port = DASH_transponder.Config.get('USB_serial_ports', 'thermocouple_usb_device')
    DASH_transponder.LOGGER.LOG(data=f'CLI\t: USB PORT: {port}', Type='info')
    with DASH_transponder.Config.Lock:
        DASH_transponder.Config.set('device_thermocouple', 'connection', 'False')
        with open(DASH_transponder.Config.file_path, 'w') as config_file:
            DASH_transponder.Config.write(config_file)
    if len(port) != 0:
        if device_con[4] is True:
            try:
                DASH_transponder.thermocouples.con.serial.close()
                DASH_transponder.thermocouples.con = None
                DASH_transponder.LOGGER.LOG(data=f'CLI\t: closed serial object successfully', Type='info')
            except (serial.SerialException, Exception) as error:
                DASH_transponder.LOGGER.LOG(data=f'CLI\t: {error}', Type='danger')
        else:
            DASH_transponder.LOGGER.LOG(data=f'CLI\t: Connection does not exists', Type='info')
    else:
        DASH_transponder.LOGGER.LOG(data=f'CLI\t: No device found ', Type='danger')

    return None


# ----------------------------USB ASSIGN--------------------------------------------------------------------------------
def USB_assign():
    """
    chiller: chiller instances to assign the port and serial object
    gauges: gauges instances to assign the port and serial object
    thermo_couples: thermo_couples instances to assign the port and serial object
    :return: success or exception

    calling function --> USB_assign()
    """
    DASH_transponder.LOGGER.LOG(data='-_', Type='line')  # ---> Log
    DASH_transponder.LOGGER.LOG(data='USB port assign begin', Type='U_text')  # ---> Log
    DASH_transponder.LOGGER.LOG(data=f'CLI\t: checking the device connection state from config file', Type='load')
    with DASH_transponder.Config.Lock:
        device_con = [eval(DASH_transponder.Config.get('device_chiller', 'connection')),
                      eval(DASH_transponder.Config.get('device_pirani1', 'connection')),
                      eval(DASH_transponder.Config.get('device_pirani2', 'connection')),
                      eval(DASH_transponder.Config.get('device_penning', 'connection')),
                      eval(DASH_transponder.Config.get('device_thermocouple', 'connection'))]

    # -----------------------------Device chiller connection------------------------------------------------------------

    DASH_transponder.LOGGER.LOG(data=f'CLI\t: read all the properties', Type='info')
    DASH_transponder.LOGGER.LOG(data=f'CLI\t: checking the device chiller', Type='load')
    port = DASH_transponder.Config.get('USB_serial_ports', 'chiller_usb_device')
    DASH_transponder.LOGGER.LOG(data=f'CLI\t: USB PORT: {port}', Type='info')
    if len(port) != 0:
        if device_con[0] is False:
            try:
                with DASH_transponder.Config.Lock:
                    DASH_transponder.chiller.port = port
                    DASH_transponder.chiller.con = serial.Serial(port=DASH_transponder.chiller.port, timeout=1)
                    DASH_transponder.Config.set('device_chiller', 'connection',
                                                'True')  # connection attribute tells the usb object state
                    with open(DASH_transponder.Config.file_path, 'w') as config_file:
                        DASH_transponder.Config.write(config_file)
                    DASH_transponder.LOGGER.LOG(data=f'CLI\t: created serial object successfully', Type='info')
            except (serial.SerialException, Exception) as error:
                if DASH_transponder.chiller.con is not None:
                    DASH_transponder.chiller.con.close()
                DASH_transponder.chiller.con = None
                DASH_transponder.LOGGER.LOG(data=f'CLI\t: {error}', Type='danger')
        else:
            DASH_transponder.LOGGER.LOG(data=f'CLI\t:Connection already exists', Type='info')
    else:
        DASH_transponder.LOGGER.LOG(data=f'CLI\t: No device found', Type='danger')

    # -------------------------------Device pirani1 connection----------------------------------------------------------

    DASH_transponder.LOGGER.LOG(data=f'CLI\t: checking the device pirani1', Type='load')
    port = DASH_transponder.Config.get('USB_serial_ports', 'pirani1_usb_device')
    DASH_transponder.LOGGER.LOG(data=f'CLI\t: USB PORT: {port}', Type='info')
    if len(port) != 0:
        if device_con[1] is False:
            try:
                with DASH_transponder.Config.Lock:
                    DASH_transponder.gauges.pirani1_port = port
                    DASH_transponder.gauges.pirani1_con = serial.Serial(port=DASH_transponder.gauges.pirani1_port,
                                                                        timeout=1)
                    DASH_transponder.Config.set('device_pirani1', 'connection', 'True')
                    with open(DASH_transponder.Config.file_path, 'w') as config_file:
                        DASH_transponder.Config.write(config_file)
                    DASH_transponder.LOGGER.LOG(data=f'CLI\t: created serial object successfully', Type='info')
            except (serial.SerialException, Exception) as error:
                if DASH_transponder.gauges.pirani1_con is not None:
                    DASH_transponder.gauges.pirani1_con.close()
                DASH_transponder.gauges.pirani1_con = None
                DASH_transponder.LOGGER.LOG(data=f'CLI\t: {error}', Type='danger')
        else:
            DASH_transponder.LOGGER.LOG(data=f'CLI\t: Connection already exists', Type='info')
    else:
        DASH_transponder.LOGGER.LOG(data=f'CLI\t: No device found', Type='danger')

    # -------------------------------Device pirani2 connection----------------------------------------------------------

    DASH_transponder.LOGGER.LOG(data=f'CLI\t: checking the device pirani2', Type='load')
    port = DASH_transponder.Config.get('USB_serial_ports', 'pirani2_usb_device')
    DASH_transponder.LOGGER.LOG(data=f'CLI\t: USB PORT: {port}', Type='info')
    if len(port) != 0:
        if device_con[2] is False:
            try:
                with DASH_transponder.Config.Lock:
                    DASH_transponder.gauges.pirani2_port = port
                    DASH_transponder.gauges.pirani2_con = serial.Serial(port=DASH_transponder.gauges.pirani2_port,
                                                                        timeout=1)
                    DASH_transponder.Config.set('device_pirani2', 'connection', 'True')
                    with open(DASH_transponder.Config.file_path, 'w') as config_file:
                        DASH_transponder.Config.write(config_file)
                    DASH_transponder.LOGGER.LOG(data=f'CLI\t: created serial object successfully', Type='info')
            except (serial.SerialException, Exception) as error:
                if DASH_transponder.gauges.pirani2_con is not None:
                    DASH_transponder.gauges.pirani2_con.close()
                DASH_transponder.gauges.pirani2_con = None
                DASH_transponder.LOGGER.LOG(data=f'CLI\t: {error}', Type='danger')
        else:
            DASH_transponder.LOGGER.LOG(data=f'CLI\t: Connection already exists', Type='info')
    else:
        DASH_transponder.LOGGER.LOG(data=f'CLI\t: No device found', Type='danger')

    # ---------------------------------Device penning connection--------------------------------------------------------

    DASH_transponder.LOGGER.LOG(data=f'CLI\t: checking the device penning', Type='load')
    port = DASH_transponder.Config.get('USB_serial_ports', 'penning_usb_device')
    DASH_transponder.LOGGER.LOG(data=f'CLI\t: USB PORT: {port}', Type='info')
    if len(port) != 0:
        if device_con[3] is False:
            try:
                with DASH_transponder.Config.Lock:
                    DASH_transponder.gauges.penning_port = port
                    DASH_transponder.gauges.penning_con = serial.Serial(port=DASH_transponder.gauges.penning_port,
                                                                        timeout=1)
                    DASH_transponder.Config.set('device_penning', 'connection', 'True')
                    with open(DASH_transponder.Config.file_path, 'w') as config_file:
                        DASH_transponder.Config.write(config_file)
                    DASH_transponder.LOGGER.LOG(data=f'CLI\t: created serial object successfully', Type='info')
            except (serial.SerialException, Exception) as error:
                if DASH_transponder.gauges.penning_con is not None:
                    DASH_transponder.gauges.penning_con.close()
                DASH_transponder.gauges.penning_con = None
                DASH_transponder.LOGGER.LOG(data=f'CLI\t: {error}', Type='danger')
        else:
            DASH_transponder.LOGGER.LOG(data=f'CLI\t: Connection already exists', Type='info')
    else:
        DASH_transponder.LOGGER.LOG(data=f'CLI\t: No device found', Type='danger')

    # ---------------------------Device thermocouples connection--------------------------------------------------------

    DASH_transponder.LOGGER.LOG(data=f'CLI\t: checking the device thermocouple', Type='load')
    port = DASH_transponder.Config.get('USB_serial_ports', 'thermocouple_usb_device')
    DASH_transponder.LOGGER.LOG(data=f'CLI\t: USB PORT: {port}', Type='info')
    if len(port) != 0:
        if device_con[4] is False:
            try:
                with DASH_transponder.Config.Lock:
                    DASH_transponder.thermocouples.port = port
                    DASH_transponder.thermocouples.con = minimalmodbus.Instrument(
                        port=DASH_transponder.thermocouples.port, slaveaddress=1)
                    DASH_transponder.thermocouples.con.serial.baudrate = 9600
                    DASH_transponder.thermocouples.con.serial.parity = serial.PARITY_EVEN
                    DASH_transponder.thermocouples.con.serial.timeout = 1
                    DASH_transponder.Config.set('device_thermocouple', 'connection', 'True')
                    with open(DASH_transponder.Config.file_path, 'w') as config_file:
                        DASH_transponder.Config.write(config_file)
                    DASH_transponder.LOGGER.LOG(data=f'CLI\t: created serial object successfully', Type='info')
            except (serial.SerialException, Exception) as error:
                if DASH_transponder.thermocouples.con is not None:
                    DASH_transponder.thermocouples.con.close()
                DASH_transponder.thermocouples.con = None
                DASH_transponder.LOGGER.LOG(data=f'CLI\t: {error}', Type='danger')
        else:
            DASH_transponder.LOGGER.LOG(data=f'CLI\t: Connection already exists', Type='info')
    else:
        DASH_transponder.LOGGER.LOG(data=f'CLI\t: No device found', Type='danger')
    return None


# --------------------------------SOCKET METHOD-------------------------------------------------------------------------
def SOCKET(Type: str):
    if Type == 'start':
        socket_server.__start_server(LOGGER=DASH_transponder.LOGGER, config=DASH_transponder.Config)
    else:
        socket_server.__server_restart(LOGGER=DASH_transponder.LOGGER, config=DASH_transponder.Config)
    while True:
        try:
            if socket_server.server_socket is not None:
                DASH_transponder.socket_server_state = True
                socket_client = socket_server.__listen_client(DASH_transponder.LOGGER,
                                                              DASH_transponder.Config)  # waiting for the DASH clients
                if socket_client is None:
                    DASH_transponder.socket_client_conn = None
                    DASH_transponder.socket_client_conn_state = False
                else:
                    DASH_transponder.socket_client_conn = socket_client
                    while True:
                        if socket_server.client_state:
                            try:
                                DASH_transponder.socket_recv()
                                if 'connection' in DASH_transponder.socket_recv_data.keys():
                                    if DASH_transponder.socket_recv_data['connection'] is False:
                                        if DASH_transponder.socket_client_conn_state is True:
                                            DASH_transponder.socket_disconnect()
                                            break
                                    else:
                                        if DASH_transponder.socket_client_conn_state is False:
                                            DASH_transponder.socket_send(data={'feed': "connected"})
                                            DASH_transponder.socket_client_conn_state = True
                                        else:
                                            DASH_transponder.socket_send(data={'feed': "connection already exits"})
                                else:
                                    feed = DASH_transponder.socket_command_sel[
                                        list(DASH_transponder.socket_recv_data.keys())[0]]()
                                    DASH_transponder.socket_send(data=feed)
                            except (socket.error, Exception) as error:
                                DASH_transponder.socket_send(data={'feed': str(error)})
                                DASH_transponder.LOGGER.LOG(data=f'socket\t: {error}', Type='danger')
                        else:
                            DASH_transponder.socket_client_conn_state = False
                            break
            else:
                DASH_transponder.socket_server_state = False
                DASH_transponder.LOGGER.LOG(data=f'socket\t: Dash socket server not active', Type='warn')
                break
        except Exception as error:
            DASH_transponder.LOGGER.LOG(data=f'socket\t: {error}', Type='danger')
    DASH_transponder.LOGGER.LOG(data=f'socket\t: SOCKET thread closed successfully', Type='danger')


# ------------------------------CLI--------------------------------------------------------------------------------------

def CLI():
    DASH_transponder.LOGGER.LOG(data='-_', Type='line')  # ---> Log
    DASH_transponder.LOGGER.LOG(data='Starting the CLI socket server', Type='U_text')  # ---> Log
    try:
        CLI_Transponder.CLI_server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        with DASH_transponder.Config.Lock:
            host = DASH_transponder.Config.get('socket_details', 'server_ip')
            port = eval(DASH_transponder.Config.get('socket_details', 'cli_port'))
        CLI_Transponder.CLI_server.bind((host, port))
        CLI_Transponder.CLI_server.listen(1)
        CLI_Transponder.CLI_server_state = True
        CLI_Transponder.CLI_method_process = True
        while CLI_Transponder.Terminate_CLI is not True:
            try:
                if CLI_Transponder.Terminate_DAQ is True:
                    while True:
                        DASH_transponder.LOGGER.LOG(
                            data=f'CLI\t: Waiting for the main thread to give command to stop CLI server', Type='warn')
                        time.sleep(5)
                        if CLI_Transponder.Terminate_CLI is True:
                            DASH_transponder.LOGGER.LOG(data=f'CLI\t: Terminating the CLI server', Type='danger')
                            break

                DASH_transponder.LOGGER.LOG(
                    data=f'CLI\t: CLI socket connection server .... waiting to accept connection', Type='load')
                CLI_Transponder.client_conn, CLI_Transponder.client_address = CLI_Transponder.CLI_server.accept()  # cli server waiting for client connection
                DASH_transponder.LOGGER.LOG(data=f'CLI\t: client socket connected', Type='info')
                while True:
                    CLI_Transponder.command_set = None
                    CLI_Transponder.master_command = None
                    CLI_Transponder.recv_data()  # receives the data from cli client
                    DASH_transponder.LOGGER.LOG(data=f'CLI\t: received data {CLI_Transponder.command_set}', Type='info')
                    cli_recv_data = CLI_Transponder.validate_recv_data()  # validates the received message is in correct format
                    if cli_recv_data == 'success':
                        if 'connection' in CLI_Transponder.command_keys:
                            if CLI_Transponder.command_set['connection'][3] is False:
                                CLI_Transponder.send_data(data=dict(connection=['\nCLI server Disconnected']))
                                CLI_Transponder.disconnect_me()
                                DASH_transponder.LOGGER.LOG(data=f'CLI\t: CLI server Disconnected ', Type='danger')
                                break
                            else:
                                CLI_Transponder.send_data(data=dict(connection=['\nCLI server connected']))
                                DASH_transponder.LOGGER.LOG(data=f'CLI\t: CLI server connected ', Type='info')

                        elif 'start_dash_socket' in CLI_Transponder.command_keys:
                            if socket_server.server_state is False:
                                try:
                                    threading.Thread(target=SOCKET, args=(
                                        'start',)).start()  # start the dash socket in separate thread
                                    CLI_Transponder.send_data(
                                        data={'start_dash_socket': ['\nInitiated start : Dash socket']})
                                except (socket.error, Exception) as error:
                                    CLI_Transponder.send_data(data=dict(start_dash_socket=['\nerror :\t' + str(error)]))
                                    DASH_transponder.LOGGER.LOG(data=f'CLI\t: {error}', Type='danger')
                            else:
                                CLI_Transponder.send_data(data={'start_dash_socket': ['\nDash server_socket is live']})
                                DASH_transponder.LOGGER.LOG(data=f'CLI\t: Dash server_socket is live ', Type='info')

                        elif 'stop_dash_socket' in CLI_Transponder.command_keys:
                            if socket_server.server_state is True:
                                try:
                                    CLI_Transponder.send_data(
                                        data={'stop_dash_socket': ['\nInitiated stop : Dash socket']})
                                    socket_server.__close_server(LOGGER=DASH_transponder.LOGGER,
                                                                 config=DASH_transponder.Config)

                                except (socket.error, Exception) as error:
                                    CLI_Transponder.send_data(data=dict(stop_dash_socket=['\nerror :\t' + str(error)]))
                                    DASH_transponder.LOGGER.LOG(data=f'CLI\t: {error} ', Type='danger')
                            else:
                                CLI_Transponder.send_data(
                                    data={'stop_dash_socket': ['\nDash server_socket is not live']})
                                DASH_transponder.LOGGER.LOG(
                                    data=f'CLI\t: Dash server_socket is not live closed default', Type='info')

                        elif 'restart_dash_socket' in CLI_Transponder.command_keys:
                            if socket_server.server_state is True:
                                try:
                                    socket_server.__close_server(LOGGER=DASH_transponder.LOGGER,
                                                                 config=DASH_transponder.Config)
                                except (socket.error, Exception) as error:
                                    DASH_transponder.LOGGER.LOG(data=f'CLI\t: {error} ', Type='danger')
                                try:
                                    threading.Thread(target=SOCKET, args=('restart',)).start()
                                    CLI_Transponder.send_data(
                                        data={'restart_dash_socket': ['\nInitiated restart : Dash socket']})
                                except (socket.error, Exception) as error:
                                    CLI_Transponder.send_data(
                                        data=dict(restart_dash_socket=['\nerror :\t' + str(error)]))
                                    socket_server.server_state = False
                                    DASH_transponder.LOGGER.LOG(data=f'CLI\t: {error} ', Type='danger')
                            else:
                                DASH_transponder.LOGGER.LOG(
                                    data=f'CLI\t: Dash socket default shutdown [normal start begins] ', Type='warn')
                                try:
                                    threading.Thread(target=SOCKET, args=(
                                        'start',)).start()  # start the dash socket in separate thread
                                    CLI_Transponder.send_data(
                                        data={'start_dash_socket': ['\nInitiated start : Dash socket']})
                                except (socket.error, Exception) as error:
                                    CLI_Transponder.send_data(data=dict(start_dash_socket=['\nerror :\t' + str(error)]))
                                    DASH_transponder.LOGGER.LOG(data=f'CLI\t: {error} ', Type='danger')

                        elif 'usb_device_assign' in CLI_Transponder.command_keys:
                            try:
                                USB_port_identifier.__port_segregate(LOGGER=DASH_transponder.LOGGER,
                                                                     config=DASH_transponder.Config)
                                USB_assign()
                                CLI_Transponder.send_data(
                                    data={'usb_device_assign': ['\n Assign complete, stored in the config file']})
                            except Exception as error:
                                CLI_Transponder.send_data(data=dict(usb_device_assign=['\nerror :\t' + str(error)]))
                                DASH_transponder.LOGGER.LOG(data=f'CLI\t: {error} ', Type='danger')
                        elif 'usb_device_resign' in CLI_Transponder.command_keys:
                            try:
                                USB_resign()
                                CLI_Transponder.send_data(
                                    data={'usb_device_resign': ['\n Resign complete, stored in the config file']})
                            except Exception as error:
                                CLI_Transponder.send_data(data=dict(usb_device_resign=['\nerror :\t' + str(error)]))
                                DASH_transponder.LOGGER.LOG(data=f'CLI\t: {error} ', Type='danger')

                        # performing other methods actions listed in the DASH_transponder
                        else:
                            try:
                                DASH_transponder.LOGGER.LOG(data=f'CLI\t: received data validated successfully',
                                                            Type='info')
                                feed = CLI_Transponder.command_sel[CLI_Transponder.master_command]()  # acts accordingly
                                DASH_transponder.LOGGER.LOG(data=f'CLI\t: Response data {feed}', Type='warn')
                                CLI_Transponder.send_data(data=feed)  # Right response or except of method
                            except Exception as error:
                                DASH_transponder.LOGGER.LOG(data=f'CLI\t: {error}', Type='danger')
                                CLI_Transponder.send_data(data={CLI_Transponder.master_command: [
                                    '\nerror: \t' + str(error)]})  # exception in the decode received message
                                continue
                    else:
                        DASH_itransponder.LOGGER.LOG(data=f'CLI\t: {cli_recv_data}', Type='danger')
                        CLI_Transponder.send_data(
                            data={CLI_Transponder.master_command: [cli_recv_data]})  # error of message decode

            except (socket.error, Exception) as error:
                DASH_transponder.LOGGER.LOG(data=f'CLI\t: {error}', Type='danger')

    except socket.error as error:
        CLI_Transponder.CLI_server_state = False
        CLI_Transponder.CLI_method_process = True
        DASH_transponder.LOGGER.LOG(data=f'CLI\t: {error}', Type='danger')


# --------------------------DATABASE LOG--------------------------------------------------------------------------------

def database_log(result: tuple):
    DASH_transponder.chiller_data = [val for val in result]
    if DASH_transponder.database_is_connected:
        try:
            DASH_transponder.LOGGER.LOG(
                data=f'MAIN\t: SET Temperature:\t{result[1]}\t|\tCURRENT Temperature:\t{result[2]}', Type='info')
            DASH_transponder.database_cursor.execute(DASH_transponder.database_query_chiller, result)
            DASH_transponder.database_connection.commit()
            DASH_transponder.LOGGER.LOG(data=f'MAIN\t: CHILLER DATA updated tp table successfully', Type='info')
        except psycopg2.Error as error:
            DASH_transponder.LOGGER.LOG(data=f'MAIN\t: {error}', Type='danger')
            DASH_transponder.database_connection.rollback()

        if DASH_transponder.sensor_data is not None:
            try:
                data = tuple(val for val in DASH_transponder.sensor_data)
                DASH_transponder.LOGGER.LOG(data=f'MAIN\t: SENSOR Values:\t {DASH_transponder.sensor_data}',
                                            Type='info')
                DASH_transponder.database_cursor.execute(DASH_transponder.database_query_sensor, data)
                DASH_transponder.database_connection.commit()
                DASH_transponder.sensor_data = None
                DASH_transponder.LOGGER.LOG(data=f'MAIN\t: SENSOR DATA updated tp table successfully', Type='info')
            except psycopg2.Error as error:
                DASH_transponder.LOGGER.LOG(data=f'MAIN\t: {error}', Type='danger')
                DASH_transponder.database_connection.rollback()
    else:
        if DASH_transponder.database_disconnected_time_state is False:
            DASH_transponder.database_disconnected_time_state = True
            DASH_transponder.database_disconnected_time = dt.datetime.now()
            with DASH_transponder.Config.Lock:
                DASH_transponder.Config.get('database', 'disconnection_time',
                                            str(DASH_transponder.database_disconnected_time))
                with open(self.DASH_Transponder.Config.file_path, 'w') as config_file:
                    self.DASH_Transponder.Config.write(config_file)

        # yet to implement the csv local logging
        DASH_transponder.LOGGER.LOG(data=f'MAIN\t: No data base connection', Type='danger')


# ---------------------------------READ SENSOR METHOD-------------------------------------------------------------------

def read_sensors():
    data_chiller = [DASH_transponder.chiller.set_temperature, DASH_transponder.chiller.current_temperature,
                    DASH_transponder.chiller.ext_temperature, DASH_transponder.chiller.run_status]
    try:
        DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Reading pirani1', Type='info')
        data_pirani1 = DASH_transponder.gauges.read_pirani1()
        DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Reading pirani1 success \n Data\t:\t{data_pirani1}', Type='info')
    except Exception as error:
        data_pirani1 = [None, None]
        DASH_transponder.LOGGER.LOG(data=f'MAIN\t: {error}  \n\t Data\t:\t{data_pirani1}', Type='danger')

    try:
        DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Reading pirani2', Type='info')
        data_pirani2 = DASH_transponder.gauges.read_pirani2()
        DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Reading pirani2 success \n Data\t:\t{data_pirani2}', Type='info')
    except Exception as error:
        data_pirani2 = [None, None]
        DASH_transponder.LOGGER.LOG(data=f'MAIN\t: {error} \n\t Data\t:\t{data_pirani2}', Type='danger')

    try:
        DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Reading penning', Type='info')
        data_penning = DASH_transponder.gauges.read_penning()
        DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Reading penning success \n Data\t:\t{data_penning}', Type='info')
    except Exception as error:
        data_penning = [None, None]
        DASH_transponder.LOGGER.LOG(data=f'MAIN\t: {error} \n\t Data\t:\t{data_penning}', Type='danger')

    DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Reading thermocouples', Type='info')
    data_thermocouples = DASH_transponder.thermocouples.read_select_channels(DASH_transponder.temperature_channels)
    DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Reading thermocouples success  \n DATA\t:\t {data_thermocouples}',
                                Type='info')
    data = data_pirani1 + data_pirani2 + data_penning + [dt.datetime.now()] + data_thermocouples + data_chiller
    DASH_transponder.sensor_data = data
    DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Sensor read completed', Type='warn')


# ------------------------PROFILE DWELL CONTROL-------------------------------------------------------------------------

def prof_ctrl_dwell(dwell: int):
    """
    # calling function --> prof_ctrl_dwell(dwell=minutes)
    :param dwell: Delta time to maintain the dwell at a particular temperature
    :return: None
    """
    DASH_transponder.LOGGER.LOG(data='-_', Type='line')  # ---> Log
    DASH_transponder.LOGGER.LOG(data='Starting the profile control dwell', Type='U_text')  # ---> Log
    while True:
        if DASH_transponder.data_log is True:  # --> check data log
            break
        if DASH_transponder.profile_reset is True:
            break
    # DASH_transponder.LOGGER.LOG(data='-_', Type='line')  # ---> Log
    # DASH_transponder.LOGGER.LOG(data='MAIN\t: Started the dwell control', Type='U_text')  # ---> Log
    local_counter = 0
    time_now_B = dt.datetime.now()
    DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Dwell start time {time_now_B}', Type='info')
    end_time = time_now_B + dt.timedelta(minutes=dwell)
    DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Dwell end time {end_time}', Type='info')
    while True:
        DASH_transponder.start_time = time.time()
        time_now = dt.datetime.now()
        if DASH_transponder.data_log is True:
            if time_now >= end_time:
                DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Exiting the dwell', Type='warn')
                break
            else:
                set_temp = DASH_transponder.chiller.set_temperature
                cur_temp = DASH_transponder.chiller.Int()
                date = dt.datetime.now()
                result = (date, set_temp, cur_temp)  # control chiller idle read
                database_log(result=result)  # database update
                if local_counter % 1 == 0:
                    local_counter = 0
                    read_sensors()  # assigning the thread to the sensor_log method
                    DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Initiating the sensor log', Type='info')
                local_counter = local_counter + 1
                DASH_transponder.stop_time = time.time()
                DASH_transponder.wait_timer()  # waits here for 6 seconds to complete
        else:
            DASH_transponder.LOGGER.LOG(data=f'MAIN\t: data log pause is True \n monitering the pause period',
                                        Type='info')
            pause_start = dt.datetime.now()
            while True:
                if DASH_transponder.profile_reset is True:
                    break
                if DASH_transponder.data_log is True:
                    DASH_transponder.LOGGER.LOG(data=f'MAIN\t: data log pause is False', Type='info')
                    break
            if DASH_transponder.profile_reset is True:
                DASH_transponder.LOGGER.LOG(data=f'MAIN\t: profile reset initiated quiting the dwell control mode',
                                            Type='warn')
                break
            if DASH_transponder.profile_change is True:
                end_time_loc = end_time
                DASH_transponder.LOGGER.LOG(
                    data=f'MAIN\t: Current dwell| \t {DASH_transponder.current_dwell} ', Type='info')
                DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Initial start time| \t {time_now_B} ', Type='info')
                end_time = time_now_B + dt.timedelta(
                    minutes=DASH_transponder.prof_ctrl_dwell[DASH_transponder.current_dwell])
                DASH_transponder.LOGGER.LOG(
                    data=f'MAIN\t: dwell has extended from {end_time_loc}|\t to {end_time}', Type='warn')
                DASH_transponder.profile_change = False
            else:
                pause_stop = dt.datetime.now()
                time_delta_pause = (pause_stop - pause_start).total_seconds() / 60
                DASH_transponder.LOGGER.LOG(
                    data=f'MAIN\t: data log pause :: start time:{pause_start}|\t stop time:{pause_stop}|\t delta:{time_delta_pause} minutes',
                    Type='info')
                end_time_loc = end_time
                end_time = end_time_loc + dt.timedelta(minutes=time_delta_pause)
                DASH_transponder.LOGGER.LOG(
                    data=f'MAIN\t: Dwell end time has changed to: {end_time} |\t from {end_time_loc} ',
                    Type='info')


# -------------------PROFILE RAMP CONTROL-------------------------------------------------------------------------------

def prof_ctrl_ramp(cur_temp: float, final_temp: float, ramp: float, device):
    """
    Upadte the precheck list for this function.
    # calling function --> prof_ctrl_ramp(10, 20, 0.2, DASH_transponder.chiller)
    :param cur_temp:
    :param final_temp:
    :param ramp:
    :param device:
    :return:
    """
    DASH_transponder.LOGGER.LOG(data='-_', Type='line')  # ---> Log
    DASH_transponder.LOGGER.LOG(data='Starting the profile control ramp', Type='U_text')  # ---> Log
    local_counter = 0
    chiller = device
    base_temperature = cur_temp
    if final_temp > cur_temp:
        local_ramp = 1 * ramp
        compare = lambda x, y: x >= y
    elif final_temp < cur_temp:
        local_ramp = -1 * ramp
        compare = lambda x, y: x <= y
    else:
        local_ramp = 0 * ramp
        compare = lambda x, y: x == y
    while True:
        DASH_transponder.start_time = time.time()
        if DASH_transponder.data_log is True:  # --> check data log
            if compare(round(base_temperature, 2), round(final_temp, 2)):
                break
            else:
                DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Current ramp added: {local_ramp}', Type='info')
                base_temperature = base_temperature + local_ramp
                set_t = (pow(base_temperature, 3) * 0.000011) + (pow(base_temperature, 2) * -0.002354) + (base_temperature *  1.403992)  -8.300359  # Co-efficients
                # 11/feb/2024 changed the co efficients changed back to daq 1 
                result = chiller.ramp_chiller(round(set_t, 3))  # control chiller ramp
                database_log(result=result)  # database update
                if local_counter % 1 == 0:
                    local_counter = 0
                    read_sensors()
                    DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Initiating the sensor log', Type='info')
                local_counter = local_counter + 1
                DASH_transponder.stop_time = time.time()
                DASH_transponder.wait_timer()  # waits here for 6 seconds to complete
        else:
            if DASH_transponder.profile_reset is True:
                DASH_transponder.LOGGER.LOG(data=f'MAIN\t: profile reset initiated quiting the ramp control mode',
                                            Type='warn')
                break
            else:
                time.sleep(3)
                DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Data log is on Pause', Type='warn')


# ------------------------PRE-REQUIREMENTS CHECK FOR PROFILE CONTROL----------------------------------------------------

def pre_check_prof_ctrl():
    DASH_transponder.LOGGER.LOG(data='-_', Type='line')  # ---> Log
    DASH_transponder.LOGGER.LOG(data='Starting the profile control pre-check', Type='U_text')  # ---> Log
    DASH_transponder.profile_ctrl_pre_check = True
    DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Checking the dwell list', Type='info')
    if len(DASH_transponder.prof_ctrl_dwell) >= 1:
        DASH_transponder.LOGGER.LOG(data=f'MAIN\t: dwell list : {DASH_transponder.prof_ctrl_dwell}',
                                    Type='info')
    else:
        DASH_transponder.LOGGER.LOG(data=f'MAIN\t: requirement not satisfied : Quitting the profile ctrl',
                                    Type='danger')
        DASH_transponder.profile_ctrl_pre_check = False
        CLI_Transponder.profile_ctrl = False
        return None

    DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Checking the temperature list', Type='info')
    if len(DASH_transponder.prof_ctrl_temperature) >= 1:
        DASH_transponder.LOGGER.LOG(data=f'MAIN\t: temperature list : {DASH_transponder.prof_ctrl_temperature}',
                                    Type='info')
    else:
        DASH_transponder.LOGGER.LOG(data=f'MAIN\t: requirement not satisfied : Quitting the profile ctrl',
                                    Type='danger')
        CLI_Transponder.profile_ctrl = False
        DASH_transponder.profile_ctrl_pre_check = False
        return None

    DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Checking the ramp rate', Type='info')
    if DASH_transponder.chiller_ramp_rate is not None:
        DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Ramp rate : {DASH_transponder.chiller_ramp_rate}', Type='info')
    else:
        DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Ramp rate is not non zero value', Type='danger')
        CLI_Transponder.profile_ctrl = False
        DASH_transponder.profile_ctrl_pre_check = False
        return None

    DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Checking the database connection', Type='info')
    if DASH_transponder.database_is_connected is True:
        DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Database connection is True', Type='info')
    else:
        DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Database connection is false', Type='danger')
        CLI_Transponder.profile_ctrl = False
        DASH_transponder.profile_ctrl_pre_check = False
        return None
    DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Checking the hardware connection', Type='info')
    with DASH_transponder.Config.Lock:
        device_con = [eval(DASH_transponder.Config.get('device_chiller', 'connection')),
                      eval(DASH_transponder.Config.get('device_pirani1', 'connection')),
                      eval(DASH_transponder.Config.get('device_pirani2', 'connection')),
                      eval(DASH_transponder.Config.get('device_penning', 'connection')),
                      eval(DASH_transponder.Config.get('device_thermocouple', 'connection'))]
    devices = ['device_chiller', 'device_pirani1', 'device_pirani2', 'device_penning', 'device_thermocouple']
    for device, dev_con in zip(devices, device_con):
        if dev_con is True:
            DASH_transponder.LOGGER.LOG(data=f'MAIN\t: {device} : OK', Type='info')
        else:
            DASH_transponder.LOGGER.LOG(data=f'MAIN\t: {device} connection issue', Type='danger')
            CLI_Transponder.profile_ctrl = False
            DASH_transponder.profile_ctrl_pre_check = False
            return None


# -----------------------PROFILE CONTROL METHOD-------------------------------------------------------------------------
def PROF_ctrl():
    DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Entering the profile control', Type='info')
    DASH_transponder.current_dwell = 0
    DASH_transponder.profile_reset = False
    DASH_transponder.data_log = False
    while True:
        if DASH_transponder.profile_reset is True:
            DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Quitting the profile control', Type='warn')
            break
        else:
            if DASH_transponder.current_dwell <= len(DASH_transponder.prof_ctrl_dwell):
                try:
                    DASH_transponder.LOGGER.LOG(
                        data=f'MAIN\t: Initiated control dwell is number:\t {DASH_transponder.current_dwell + 1}',
                        Type='warn')
                    prof_ctrl_dwell(dwell=DASH_transponder.prof_ctrl_dwell[DASH_transponder.current_dwell])
                    prof_ctrl_ramp(
                        cur_temp=float(DASH_transponder.prof_ctrl_temperature[DASH_transponder.current_dwell]),
                        final_temp=float(DASH_transponder.prof_ctrl_temperature[DASH_transponder.current_dwell + 1]),
                        ramp=float(DASH_transponder.chiller_ramp_rate), device=DASH_transponder.chiller)
                    DASH_transponder.current_dwell = DASH_transponder.current_dwell + 1
                except Exception as error:
                    DASH_transponder.LOGGER.LOG(data=f'MAIN\t: {error}', Type='danger')
            else:
                break
    DASH_transponder.LOGGER.LOG(data=f'MAIN\t: completed profile control', Type='info')
    return 'completed profile control'


def DAQ_start_sequence():
    pass


def DAQ_stop_sequence():
    pass


if __name__ == '__main__':
    # Execute the 'clear' command
    subprocess.call('clear', shell=True)
    DASH_transponder.LOGGER.LOG(data='\033[1m\033[6m StarOps Pvt Ltd Thermal cycling laboratory \033[0m',
                                Type='U_text')  # ---> Log
    # """
    CLI_Transponder.CLI_method_process = False
    CLI_Transponder.master_command = None
    cli = threading.Thread(target=CLI, args=())
    cli.start()
    while True:
        # waiting for the CLI socket to start
        if CLI_Transponder.CLI_method_process is True:
            break
        else:
            continue
    if CLI_Transponder.CLI_server_state is False:
        pass
    else:
        while True:
            if CLI_Transponder.profile_ctrl is True:
                pre_check_prof_ctrl()
                if DASH_transponder.profile_ctrl_pre_check is False:
                    DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Failed to satisfy the pre-check', Type='danger')
                else:
                    PROF_ctrl()  # starting the profile ctrl with the main thread
            else:
                if CLI_Transponder.Terminate_DAQ is True:
                    if socket_server.server_state is True:
                        socket_server.__close_server(LOGGER=DASH_transponder.LOGGER, config=DASH_transponder.Config)
                    USB_resign()
                    CLI_Transponder.Terminate_CLI = True
                    DASH_transponder.LOGGER.LOG(data=f'MAIN\t: Thread End successfully', Type='danger')
                    break

    # """
