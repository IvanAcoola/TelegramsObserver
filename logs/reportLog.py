import datetime
import os


LOGS_PATH = 'bot_logs/'


class ReportLog:
    def __init__(self, _text: str = ''):
        self.text = _text
        self.path = LOGS_PATH + datetime.date.today().strftime('%Y-%m-%d') + '.log'
        os.makedirs(LOGS_PATH, exist_ok=True)

    def save(self):
        if os.path.isfile(self.path):
            os.remove(self.path)
        with open(self.path, 'w') as f:
            f.write(self.text)

    def read(self, _date: datetime.date):
        self.path = LOGS_PATH + _date.strftime('%Y-%m-%d') + '.log'
        if os.path.isfile(self.path):
            with open(self.path, 'r') as f:
                self.text = f.read()
            return True
        return False
