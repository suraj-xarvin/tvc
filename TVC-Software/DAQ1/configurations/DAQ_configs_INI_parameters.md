# Daq program config parameters 
Daq program will continuously use the daq_configuration.ini file throughout the 
execution. Updating the parameters will be key to run this above-mentioned 
software without eny exception.
### *This section will help you to understand and update every parameter noted in the .INI file*
An initialization file is a configuration file format commonly used to store ***settings*** and
***configuration*** for the software applications. It consists of simple text-based ***key-value***
pairs, organised into sections.\
A configparser python3 tool used to get the read write and read access to the config file.\
***Note:*** pip3 command for installing the configparser.
> ***pip3 install configparser***
## The below section will give you a better idea

![](/home/girisha/Documents/Girisha_avionics/Thermal_vacuum_chamber/tvac_gui/TVAC_V3_HOST/DAQ/DAQ_ext_files/Images/DAQ_INI_format.png)

## This section includes parameter property definitions

***NOTE: Before starting process check, update and modify the config file using the DAQ software CLI.
and follow the mentioned value for respective parameter, In case you enter wrong value DAQ will raise exception.
Follow the notation mentioned below.*** 
> ### key =<span style= "color:green;"> value <span style= "color:#1C81A5;"> -> possible entries for value
> ### <span style= "color:#1C81A5;"> **--> description:** Information about the <span style= "color:white;"> key

> **[requirement_modules]**
> 1. **software_state = <span style="color:green;"> True** <span style="color:#1C81A5;"> -> True / False \
**--> description :** software state variable will hold the value boolean, this will update by the DAQ itself after checking the requirements are satisfied[True] or not [False].
> 2. **scrip_location = requirements/requirements.text** <span style="color:#1C81A5;"> -> " " / path \
**-->description:** path to the requirements.txt file, No path value raises exception.

> **[device_pirani@] [device_penning@] [device_chiller@]**
> 1. ***pirani@_connection = False***  <span style="color:#1C81A5;"> -> True / False \
> **--> description :** Updated by circular Daq peripherals check DAQ will update the state based on the connection.
> 2. ***pirani@_usb_serial_vid = 4292*** <span style="color:#1C81A5;"> ->vNone / number \
> **--> description :** VID--> vendor ID of serial converter.
> 3. ***pirani@_usb_serial_pid = 60000*** <span style="color:#1C81A5;"> -> None / number \
> **--> description :** PID--> product ID of serial converter.
> 4. ***pirani@_value_unit = mbar*** <span style="color:#1C81A5;"> -> mbar/Torr/kpa \
> **--> description :** update the units based on the unit present/set in the pirani1 gauge.
> Note: This section represents same has other usb device also *[eg: pirani1,pirani2, penning, chiller]*

