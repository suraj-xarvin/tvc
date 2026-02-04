from configparser import ConfigParser
import threading
import time
import numpy as np

config = ConfigParser()
path_2_config_file = "test.ini"
config.read(path_2_config_file)
config.file_path = path_2_config_file


def write1():
    for _ in range(100):
        config.set('test_type', 'name', f'{np.random.randint(10, 50)}')
        config.set('test_type', 'age', f'{np.random.randint(10, 50)}')
        with open(config.file_path, 'w') as config_file:
            config.write(config_file)
        print(config.get('test_type', 'name'))
        print(config.get('test_type', 'age'))


def write2():
    while True:
        print(config.get('test_type', 'name'))
        print(config.get('test_type', 'age'))


wr1 = threading.Thread(target=write1, args=())
wr2 = threading.Thread(target=write2, args=())
wr1.start()
wr2.start()
wr1.join()
wr2.join()
