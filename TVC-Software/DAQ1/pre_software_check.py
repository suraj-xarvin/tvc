import socket
from pkg_resources import get_distribution
import configparser
from logging_display import Print


config = configparser.ConfigParser()
path_2_config_file = "configurations/daq_configurations.ini"
config.read(path_2_config_file)
config.file_path = path_2_config_file
LOGGER = Print()


def __IP_address_get():
    """

    :param LOGGER: It is an object will log the output information to the log file
    :param config: It will write/read the configuration file defined
    :return: no return
    """
    LOGGER.LOG(data='-_', Type='line')  # ---> Log
    LOGGER.LOG(data='scanning the IP address of the machine', Type='U_text')  # ---> Log
    LOGGER.LOG(data='scanning.....', Type='load')  # ---> Log
    # Access the return value, if any
    try:
        # Create a temporary socket to get the local IP address
        temp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        LOGGER.LOG(data='Temporary socket created to get the local ip address', Type='info')  # ---> Log
        temp_socket.connect(('8.8.8.8', 80))  # Connect to a known external server
        LOGGER.LOG(data='Temporary socket address:\t8.8.8.8 port:\t80', Type='info')  # ---> Log
        local_ip_address = temp_socket.getsockname()[0]
        temp_socket.close()
        LOGGER.LOG(data='Temporary socket closed successfully', Type='info')  # ---> Log
        return_value = [0, local_ip_address]
    except socket.error as error:
        return_value = [-1, f'{error}']
    if return_value[0] == -1:
        LOGGER.LOG(data='scanning the IP address failed', Type='danger')  # ---> Log
        LOGGER.LOG(data=f'{return_value[1]}', Type='danger')  # ---> Log
        config.set('socket_details', 'software_state', 'False')
        with open(config.file_path, 'w') as config_file:
            config.write(config_file)
    if return_value[0] == 0:
        LOGGER.LOG(data='scanning the IP address successful', Type='info')  # ---> Log
        LOGGER.LOG(data=f'IP : {return_value[1]}', Type='warn')  # ---> Log
        config.set('socket_details', 'server_ip', f'{return_value[1]}')
        config.set('socket_details', 'software_state', 'True')
        with open(config.file_path, 'w') as config_file:
            config.write(config_file)


def __check_requirements():
    """

    :param LOGGER: It is an object will log the output information to the log file
    :param config: It will write/read the configuration file defined
    :return: no return

    """
    LOGGER.LOG(data='-_', Type='line')  # ---> Log
    LOGGER.LOG(data='scanning the requirements', Type='U_text')  # ---> Log
    with open(config.get('requirement_modules', 'scrip_location'), 'r') as file:
        requirements = file.readlines()
    requirements = [line.strip() for line in requirements if not line.startswith('#')]
    config.set('requirement_modules', 'software_state', 'True')
    with open(config.file_path, 'w') as config_file:
        config.write(config_file)
    for requirement in requirements:
        LOGGER.LOG(data=f'scanning..... {requirement}', Type='load')  # ---> Log
        try:
            # Get the distribution object for the requirement
            distribution = get_distribution(requirement)

            # Get the module name and version
            module_name = distribution.key
            module_version = distribution.version

            # Print the module name and version
            LOGGER.LOG(data=f" found {module_name}=={module_version}", Type='info')  # ---> Log

        except Exception as error:
            # Handle the case where the module is not installed
            LOGGER.LOG(data=f"{requirement} is not installed", Type='danger')  # ---> Log
            LOGGER.LOG(data=f"{error}", Type='danger')  # ---> Log
            config.set('requirement_modules', 'software_state', 'False')
            with open(config.file_path, 'w') as config_file:
                config.write(config_file)
            try:
                # noinspection PyUnboundLocalVariable
                LOGGER.LOG(data=f"found {get_distribution(module_name).version}",
                           Type='info')  # ---> Log
            except Exception as error:
                LOGGER.LOG(data=f"No other versions of {module_name} found", Type='warn')  # ---> Log
                LOGGER.LOG(data=f"{error}", Type='warn')  # ---> Log


def software_pre_check():
    LOGGER.LOG(data='software pre check started', Type='U_text')  # ---> Log
    __check_requirements()
    __IP_address_get()


if __name__ == '__main__':
    software_pre_check()
