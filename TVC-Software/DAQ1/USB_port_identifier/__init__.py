import serial.tools.list_ports as ser_ports


def __port_segregate(LOGGER: object, config: object):
    LOGGER.LOG(data='_-', Type='line')  # ---> Log
    LOGGER.LOG(data='beginning the usb port segregate.', Type='U_text')  # ---> Log
    LOGGER.LOG(data='Fetching the port_scanning_order from config file.', Type='load')  # ---> Log
    port_scanning_order = config.get('USB_serial_ports', 'port_scanning_order').split(',')
    LOGGER.LOG(data=f'\033[3m{port_scanning_order}\033[0m', Type='info')  # ---> Log
    port_scanning_order_vid = list()
    port_scanning_order_pid = list()
    port_scanning_order_serial_no = list()
    LOGGER.LOG(data='Fetching the VendorID and ProductID from config file.', Type='info')  # ---> Log
    try:
        for device in port_scanning_order:
            port_scanning_order_pid.append(eval(config.get(f'device_{device}', f'usb_serial_pid')))
            port_scanning_order_vid.append(eval(config.get(f'device_{device}', f'usb_serial_vid')))
            port_scanning_order_serial_no.append(config.get(f'device_{device}', f'serial_number'))
    except Exception as error:
        LOGGER.LOG(data=str(error), Type='danger')  # ---> Log
        return
    log = f'\033[3m VendorID: {" | ".join([" --> ".join([str(name),str(VID)]) for name,VID in zip(port_scanning_order, port_scanning_order_vid)])}\033[0m'
    LOGGER.LOG(data=log, Type='info')  # ---> Log
    log = f'\033[3m ProductID: {" | ".join([" --> ".join([str(name), str(PID)]) for name, PID in zip(port_scanning_order, port_scanning_order_pid)])}\033[0m'
    LOGGER.LOG(data=log, Type='info')  # ---> Log
    log = f'\033[3m serial number: {" | ".join([" --> ".join([str(name), str(srn)]) for name, srn in zip(port_scanning_order, port_scanning_order_serial_no)])}\033[0m'
    LOGGER.LOG(data=log, Type='info')  # ---> Log
    LOGGER.LOG(data='scanning the available usb ports.', Type='load')  # ---> Log
    avail_USB_ports = [port for port in ser_ports.comports()]
    log = " | ".join([port.device for port in avail_USB_ports])
    LOGGER.LOG(data=log, Type='info')  # ---> Log
    LOGGER.LOG(data='started port segregation.', Type='info')  # ---> Log
    for Vid, Pid, k_port, ser_no in zip(port_scanning_order_vid, port_scanning_order_pid, port_scanning_order, port_scanning_order_serial_no):
        LOGGER.LOG(data=f'scanning... for the device \033[3m{k_port}\033[0m.', Type='load')  # ---> Log
        if Vid is None or Pid is None:
            LOGGER.LOG(data=f'Mention the VID and PID for the \033[3m\033[4m{k_port}_device  in the config file.\033[0m',
                       Type='danger')  # ---> Log
            continue
        config.set('USB_serial_ports', f'{k_port}_usb_device', '')
        with open(config.file_path, 'w') as config_file:
            config.write(config_file)
        for usb_dev in avail_USB_ports:
            if Vid == usb_dev.vid and Pid == usb_dev.pid and ser_no == str(usb_dev.serial_number):
                LOGGER.LOG(data=f'found  {k_port}_device on the usb device :\t \033[3m\033[4m{usb_dev.device}\033[0m.',
                           Type='info')  # ---> Log
                config.set('USB_serial_ports', f'{k_port}_usb_device', str(usb_dev.device))
                with open(config.file_path, 'w') as config_file:
                    config.write(config_file)
                continue
        if len(config.get('USB_serial_ports', f'{k_port}_usb_device')) == 0:
            LOGGER.LOG(data=f'{k_port}_device not found or not connected, check the connection and try again.',
                       Type='danger')  # ---> Log
