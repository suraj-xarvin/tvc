#! /venv python3
__author__ = "Girisha BB"

__version__ = "2.0"
__maintainer__ = "Girisha BB"
__email__ = "girish.bb@starops.in"
__status__ = "Production"

# -----------------------------------------------------------------------------------------------
import time
import re
import datetime as dt


class Chiller:
    serial_id: int
    con: None
    port: str

    def __init__(self):
        self.port = ''
        self.con = None
        self.serial_id = 0
        self.result = str()
        self.setpoint = 1
        self.high_limit = float()
        self.low_limit = float()
        self.set_temperature = float()
        self.current_temperature = float()
        self.run_status = list()
        self.ext_temperature = 0.00

    def read_limits(self):
        """
        :return:  operating limits of chiller
        """
        if self.con.is_open:
            self.result = ''
            self.con.write('GET HIGH\r\n'.encode(encoding="ascii", errors="strict"))
            time.sleep(1)
            self.result = self.con.read_until(b'}').decode("unicode_escape")
            if len(self.result) > 0:
                self.high_limit = float(self.result.split(':')[1][1:-2])
            else:
                self.high_limit = -1
            self.result = ''
            self.con.write('GET LOW\r\n'.encode(encoding="ascii", errors="strict"))
            self.result = self.con.read_until(b'}').decode("unicode_escape")
            if len(self.result) > 0:
                self.low_limit = float(self.result.split(':')[1][1:-2])
            else:
                self.low_limit = -1
            return [self.high_limit, self.low_limit]

        else:
            return 'serial device not found...!'

    def read_sp(self):
        """

        :return: returns the all three set points and current set point
        """
        if self.con.is_open:
            self.result = ''
            self.con.write('GET SP\r\n'.encode(encoding="ascii", errors="strict"))
            self.result = self.con.read_until(b'}').decode("unicode_escape")
            self.result = self.result.split(':')[1][1:-2]
            return [self.result]
        else:
            return [None]

    def read_status(self):
        """
        :return: list: returns sequential results
        chiller commands for getting the status of machine
        eval "status"
        """
        if self.con.is_open:
            self.result = ''
            self.con.write('GET STATE\r\n'.encode(encoding="ascii", errors="strict"))
            self.result = self.con.read_until(b'}').decode("unicode_escape")
            if len(self.result) > 0:
                self.run_status = self.result.split(':')[1][1:-2]
            return [self.run_status]
        else:
            return ['serial device not found...!']

    def chiller_run(self, run: str):
        """

        :type run: str , expected value / start | stop
        :param run: chiller stop and start command
        :return: successful set of command
        chiller run command for turning on | off
        eval "start" --> turning on | eval "stop" --> turning off
        """
        if self.con.is_open:
            self.con.write(f'{run}\r\n'.encode(encoding="ascii", errors="strict"))
            self.result = self.con.read_until(b'}').decode("unicode_escape")
            if len(self.result.replace(' ', "")) == 0:
                self.result = run
            else:
                self.result = self.result.split(' ')[1][0:-2]
            return self.result
        else:
            return None

    def ramp_chiller(self, step_temp: float):
        """

        :type step_temp: int eg: 0.1 | 1.0 | -30.0
        :param step_temp: step temperature is that chiller increment for given interval
        of three set points from chiller definition, default
        we use sp1, later on this argument can be changed if required.
        :return: set_temp, curr_temp: returns the successful updating the chiller set point at specific frequency
        chiller commands for setting the temperature for selected set point

        eval "temp(set_point, temperature)"
        """
        if self.con.is_open:
            self.result = ''
            self.con.write(f'SET SP {str(step_temp)})"\r\n'.encode(encoding="ascii", errors="strict"))
            self.result = self.con.read_until(b'}').decode("ascii")
            if len(self.result) > 0:
                self.set_temperature = self.result.split(':')[1][1:-2]
            else:
                self.set_temperature = -1
            self.Int()
            out = (dt.datetime.now(), self.set_temperature, self.current_temperature)
            return out
        else:
            out = (dt.datetime.now(), None, None)
            return out

    def Int(self):
        """

        :return: Internal bath temperature of chiller
        """
        if self.con.is_open:
            try:
                self.result = ''
                self.con.write('GET INT\r\n'.encode(encoding="ascii", errors="strict"))
                self.result = self.con.read_until(b'}').decode("unicode_escape")
                if len(self.result) > 0:
                    self.current_temperature = float(self.result.split(':')[1][1:-2])
                else:
                    self.current_temperature = -1
                return self.current_temperature
            except:
                return self.current_temperature

    def compressor_limit(self, limit):
        """

        :param limit: is an integer number to set compressor cutoff limit
        :return:string of response from chiller
        """
        if self.con.is_open:
            self.con.write(f'GET CLIM\r\n'.encode(encoding="ascii", errors="strict"))
            self.result = self.con.read_until('}').decode("unicode_escape")

    def chiller_close(self):
        """

        :return: success if selected port is open
        """
        if self.con.is_open:
            self.con.close()
            return 'success'
        else:
            return str(self.port) + 'is not opened'


