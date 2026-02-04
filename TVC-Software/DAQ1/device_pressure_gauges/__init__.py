#! /venv python3
__author__ = "Girisha BB"

__version__ = "2.0"
__maintainer__ = "Girisha BB"
__email__ = "girish.bb@starops.in"
__status__ = "Production"

# -----------------------------------------------------------------------------------------------
import time
import serial
import re
import datetime as dt
import serial.tools.list_ports as lp
import configparser

config = configparser.ConfigParser()
path_2_config_file = "configurations/daq_configurations.ini"
config.read(path_2_config_file)


class gauges:
    def __init__(self):
        self.pirani1_con = ''
        self.pirani2_con = ''
        self.penning_con = ''
        self.pirani1_port = ''
        self.pirani2_port = ''
        self.penning_port = ''

    def read_pirani2(self):
        if self.pirani2_con.is_open:
            self.pirani2_con.write('*0S1\r'.encode(encoding='ascii', errors='strict'))
            s = self.pirani2_con.read_until('}').decode("ascii").replace('\r', '')
            if len(s) > 0:
                if '0S' in s:
                    if s[-2] == '0':
                        t = -1 * int(s[-1])
                        pressure = '{:.2e}'.format(float(s[3] + '.' + s[4]) * pow(10, t))
                        return [float(pressure), float(pressure) * 0.7500616827]
                    else:
                        t = int(s[-1])
                        pressure = '{:.2e}'.format(float(s[3] + '.' + s[4]) * pow(10, t))
                        return [float(pressure), float(pressure) * 0.7500616827]
                else:
                    return [None, None]
            else:
                return [-1, -1]

    def read_pirani1(self):
        if self.pirani1_con.is_open:
            """
            self.pirani1_con.write('*0S1\r'.encode(encoding='ascii', errors='strict'))
            s = self.pirani1_con.read_until('}').decode("ascii").replace('\r', '')
            if len(s) > 0:
                if '0S' in s:
                    if s[-2] == '0':
                        t = -1 * int(s[-1])
                        pressure = '{:.2e}'.format(float(s[3] + '.' + s[4]) * pow(10, t))
                        return [float(pressure), float(pressure) * 0.7500616827]
                    else:
                        t = int(s[-1])
                        pressure = '{:.2e}'.format(float(s[3] + '.' + s[4]) * pow(10, t))
                        return [float(pressure), float(pressure) * 0.7500616827]
                else:
                    return [s, None]
            else:
                return ['Nan', 'Nan']
            """
            return [-1, -1]

    def read_penning(self):
        if self.penning_con.is_open:
            self.penning_con.write('*0S1\r'.encode(encoding='ascii', errors='strict'))
            s = self.penning_con.read_until('}').decode("ascii").replace('\r\n', '')
            if len(s) > 0:
                if '0N' in s:
                    return [None, None]
                else:
                    if s[-3] == '0':
                        t = -1 * int(s[-2:])
                        pressure = '{:.2e}'.format(float(s[-5] + '.' + s[-4]) * pow(10, t))
                        return [float(pressure), float(pressure) * 0.7500616827]
                    else:
                        t = int(s[-2:])
                        pressure = '{:.2e}'.format(float(s[-5] + '.' + s[-4]) * pow(10, t))
                        return [float(pressure), float(pressure) * 0.7500616827]
            else:
                return [-1, -1]


def port_segregate(ports_ids):
    usb_port_device = list()
    usb_port_device.clear()
    Ports = [port for port in serial.tools.list_ports.comports()]
    for port_id in ports_ids:
        if port_id == 0:
            for Port in Ports:
                print(Port.serial_number)
                print(Port.manufacturer)
                if Port.manufacturer == 'Prolific Technology Inc.':
                    usb_port_device.append(Port.device)
        else:
            for Port in Ports:
                if port_id == Port.serial_number:
                    usb_port_device.append(Port.device)
    return usb_port_device


if __name__ == "__main__":
    gauge = gauges()
    print(gauge.penning_serial_id)
    port = [gauge.pirani1_serial_id, 0, gauge.pirani2_serial_id, gauge.penning_serial_id]
    print(port)
    ports = port_segregate(port)
    print(ports)
    gauge.penning_port = ports[0]
    print(gauge.penning_port)
    gauge.penning = serial.Serial(
        port=gauge.penning_port,
        baudrate=9600,
        parity=serial.PARITY_NONE,
        stopbits=serial.STOPBITS_ONE,
        bytesize=serial.EIGHTBITS, timeout=2
    )
    while True:
        time.sleep(1)
        print('sending')
        print(gauge.read_penning())
