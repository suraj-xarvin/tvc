import subprocess


def print_in_terminal(value, terminal_id):
    if terminal_id == 1:
        terminal_cmd = [
            'gnome-terminal',
            '--',
            'bash',
            '-c',
            f'echo "{value}"; while true; do sleep 1; done'
        ]
    elif terminal_id == 2:
        terminal_cmd = [
            'gnome-terminal',
            '--',
            'bash',
            '-c',
            f'echo "{value}"; while true; do sleep 1; done'
        ]
    else:
        print("Invalid terminal ID")
        return

    subprocess.Popen(terminal_cmd)


while True:
    # Example usage
    print_in_terminal("Print in Terminal 1", 1)
    print_in_terminal("Print in Terminal 2", 2)
