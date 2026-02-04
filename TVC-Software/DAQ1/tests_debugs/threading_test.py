import threading
import time
from configparser import ConfigParser

# Create an RLock for the config object
config_lock = threading.RLock()

# Create the config object
config = ConfigParser()
# Add a section and an option
config.add_section('section')
config.set('section', 'option', 'value')

# Write the config to a file
with open('config.ini', 'w') as config_file:
    config.write(config_file)


# Read the config object while another thread holds the lock
def read_config():
    with config_lock:
        # Perform some read operations on the config object
        value = config.get('section', 'option')
        print("Read value:", value)


# Acquire the lock and perform some write operations
def write_config():
    with config_lock:
        # Perform some write operations on the config object
        config.set('section', 'option', 'ASTRO')
        # Write the config to a file
        with open('config.ini', 'w') as config_file:
            config.write(config_file)


# Start the thread to read the config


# Acquire the lock and perform write operations
t = threading.Thread(target=read_config)
t.start()
t.join()
write_config()
t = threading.Thread(target=read_config)
t.start()
t.join()
