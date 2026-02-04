import time
import minimalmodbus
import serial


class Thermocouples:
    def __init__(self):
        self.port = ''
        self.con = ''
        self.all_channel_data = list()
        self.sel_channel_data = list()

    def read_channels_all(self):
        self.all_channel_data.clear()
        for i in range(4, 20):
            try:
                data = self.con.read_register(i, 0, 3, signed=True)
                if len(str(data)) > 0:
                   self.all_channel_data.append(data/ 10)
                else:
                   self.all_channel_data.append(None)
            except Exception as error:
                print(error)
                self.all_channel_data.append(None)

    def read_select_channels(self, data: list):
        self.read_channels_all()
        self.sel_channel_data.clear()
        for chanel in data:
            temp = self.all_channel_data[int(chanel[1:])-1]
            kel = temp + 273
            self.sel_channel_data.extend([round(temp, 2), round(kel, 2)])
        return self.sel_channel_data

if __name__ == '__main__':
    thermocouples = Thermocouples()
    thermocouples.con = minimalmodbus.Instrument(port='/dev/ttyUSB0', slaveaddress=1)
    thermocouples.con.serial.baudrate = 9600
    thermocouples.con.serial.parity = serial.PARITY_EVEN
    thermocouples.con.serial.timeout = 1
    while True:
       time.sleep(2)
       print(thermocouples.read_select_channels(['t9','t10','t11','t12','t13','t14','t15','t16']))  # 't1','t2','t3','t4','t5','t6','t7','t8','t9','t10','t11','t12','t13','t14','t15','t16'

