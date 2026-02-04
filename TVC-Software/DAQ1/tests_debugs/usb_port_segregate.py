import serial.tools.list_ports as ser_ports
import configparser

config = configparser.ConfigParser()
path_2_config_file = "../configurations/daq_configurations.ini"
config.read(path_2_config_file)

port_scanning_order = config.get('USB_serial_ports', 'port_scanning_order').split(',')
port_scanning_order_vid = list()
port_scanning_order_pid = list()
for device in port_scanning_order:
    port_scanning_order_pid.append(eval(config.get(f'device_{device}', f'{device}_usb_serial_pid')))
    port_scanning_order_vid.append(eval(config.get(f'device_{device}', f'{device}_usb_serial_vid')))


avail_USB_ports = [port for port in ser_ports.comports()]
usb_device_path = {key: None for key in port_scanning_order}

for Vid, Pid, K_port in zip(port_scanning_order_vid, port_scanning_order_pid, port_scanning_order):
    if Vid is None or Pid is None:
        print('Mentioned vid and pid in config file')
        continue
    for usb_dev in avail_USB_ports:
        if Vid == usb_dev.vid and Pid == usb_dev.pid:
            print(usb_dev.vid, usb_dev.pid)
            usb_device_path[K_port] = usb_dev.device


print(usb_device_path)

