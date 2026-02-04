import time
import colorama
from colorama import Fore, Style
import shutil

"""
# Initialize colorama
colorama.init()

# Define the loading symbols
symbols = ['|', '/', '-', '\\']

# Function to display the loading symbol
def show_loading_symbol():
    for symbol in symbols:
        # Clear the previous line and move the cursor to the beginning
        print('\033[2K', end='\r')

        # Print the loading symbol with green color
        print(Fore.GREEN + symbol + Style.RESET_ALL, end='', flush=True)

        # Pause for a short duration
        time.sleep(0.1)

# Call the function to display the loading symbol
show_loading_symbol()

# Reset colorama
colorama.deinit()
"""

"""
def Print_line():
    columns, _ = shutil.get_terminal_size()
    line_char = "*"
    line = line_char * (int(columns)//2)
    print(line)

Print_line()
"""


def underline_text(text):
    return colorama.Style.BRIGHT + colorama.Fore.BLUE + colorama.f + '\t\t\t'+f"\033[4m{text}\033[0m"

# Usage
print(underline_text("Underlined Text"))
