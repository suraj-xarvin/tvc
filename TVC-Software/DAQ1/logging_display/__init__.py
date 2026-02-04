import colorama as coloring
import logging as log
import time
import os
import inspect
import shutil


class Print:
    def __init__(self):
        self.name = 'Custom logger'
        self.log_select = dict(
            info=self.info_log,
            warn=self.warning_log,
            danger=self.danger_log,
            load=self.loading_log,
            line=self.add_line,
            U_text=self.underline_text,
        )
        self.data = ''
        self.path = os.path.join(os.path.dirname(os.path.abspath(__file__)) + '/DAQ.log')

        log.basicConfig(level=log.DEBUG, filemode='w', filename=self.path,
                        format='%(asctime)s - %(levelname)s - %(message)s', )

    def info_log(self):
        print(
            f'{coloring.Fore.BLUE}{coloring.Style.BRIGHT}\nDAQ\t:\t{coloring.Style.RESET_ALL}'
            f'{coloring.Fore.GREEN}{self.data}')

        log.debug(
            f'{coloring.Fore.BLUE}{coloring.Style.BRIGHT}\nDAQ\t:\t{coloring.Style.RESET_ALL}'
            f'{coloring.Fore.GREEN}{self.data}{coloring.Style.RESET_ALL}')

    def warning_log(self):
        print(
            f'{coloring.Fore.BLUE}{coloring.Style.BRIGHT}\nDAQ\t:\t{coloring.Style.RESET_ALL}'
            f'{coloring.Fore.YELLOW}{self.data}\n')
        log.warning(
            f'{coloring.Fore.BLUE}\nDAQ\t:\t{coloring.Style.RESET_ALL}'
            f'{coloring.Fore.YELLOW}{self.data}{coloring.Style.RESET_ALL}')

    def danger_log(self):
        print(
            f'{coloring.Fore.BLUE}{coloring.Style.BRIGHT}\nDAQ\t:\t{coloring.Style.RESET_ALL}'
            f'{coloring.Fore.RED}{self.data}')
        log.exception(
            f'{coloring.Fore.BLUE}\nDAQ\t:\t{coloring.Style.RESET_ALL}'
            f'{coloring.Fore.RED}{self.data}{coloring.Style.RESET_ALL}')

    def loading_log(self):
        coloring.init()
        symbols = ['|', '/', '-', '\\']

        for symbol in symbols:
            # Clear the previous line and move the cursor to the beginning
            print('\033[2K', end='\r')

            # Print the loading symbol with green color
            print(
                coloring.Fore.BLUE + coloring.Style.BRIGHT + 'DAQ\t:\t' + coloring.Fore.YELLOW + self.data + '\t\t' + coloring.Fore.GREEN + symbol,
                end='', flush=True)
            log.debug(
                f'{coloring.Fore.BLUE}\nDAQ\t:\t{coloring.Style.RESET_ALL}'
                f'{coloring.Fore.CYAN}{self.data}{coloring.Style.RESET_ALL}')
            # Pause for a short duration
            time.sleep(0.1) #changed from 0.5 to 0.1
        coloring.deinit()

    def add_line(self):
        screen_len, _ = shutil.get_terminal_size()
        line = (int(screen_len) // 2) * self.data
        print(f'{coloring.Fore.LIGHTWHITE_EX}{coloring.Style.BRIGHT}\n{line}{coloring.Style.RESET_ALL}')
        log.info(f'{coloring.Fore.BLACK}{coloring.Style.BRIGHT}\n{line}{coloring.Style.RESET_ALL}')

    def underline_text(self):
        screen_len, _ = shutil.get_terminal_size()
        start_len = (screen_len//2) - (len(self.data)//2)
        temp_data = coloring.Style.BRIGHT + coloring.Fore.BLUE + ' ' * int(start_len) + f"\033[4m{self.data}\033[0m"
        print(temp_data)
        log.info(f'\n{temp_data}{coloring.Style.RESET_ALL}')

    def LOG(self, data: str, Type: str):
        self.data = data
        self.log_select[Type]()
