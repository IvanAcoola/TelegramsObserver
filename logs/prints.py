import datetime
import os

LOGS_PATH = 'bot_logs/'

class PrintLog:
    def __init__(self, _name: str = 'bot.log'):
        self.path = 'bot_logs/' + _name
        if not os.path.isfile(self.path):
            os.makedirs(LOGS_PATH, exist_ok=True)
            with open(self.path, 'w+') as f:
                f.write('[ - Bot logs - ]\n')

    def print_log(self, _text: str):
        dt = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        print(f'[ {dt} ] {_text}')
        with open(self.path, 'a') as f:
            f.write(f'[ {dt} ] {_text}\n')
