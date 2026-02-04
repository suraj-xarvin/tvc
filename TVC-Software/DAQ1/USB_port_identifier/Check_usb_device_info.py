import serial.tools.list_ports as ser_ports
import shutil
avail_USB_ports = [port for port in ser_ports.comports()]

for device in avail_USB_ports:
    line = '-' * shutil.get_terminal_size()[0]
    print(line)
    print('\033[4m Device device\033[0m\t\t:', device.device)
    print('\033[4m Device name\033[0m\t\t:', device.name)
    print('\033[4m Device description\033[0m\t:', device.description)
    print('\033[4m Device hwid\033[0m\t\t:', device.hwid)
    print('\033[4m Device vid\033[0m\t\t:', device.vid)
    print('\033[4m Device pid\033[0m\t\t:', device.pid)
    print('\033[4m Device serial_number\033[0m\t:', device.serial_number)
    print('\033[4m Device location\033[0m\t:', device.location)
    print('\033[4m Device manufacturer\033[0m\t:', device.manufacturer)
    print('\033[4m Device product\033[0m\t\t:', device.product)
    print('\033[4m Device interface\033[0m\t:', device.interface)
