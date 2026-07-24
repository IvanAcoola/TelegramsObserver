import asyncio

import dotenv
import os

import telebot
from apscheduler.schedulers.background import BackgroundScheduler
from pytz import timezone

from db.models import user
from news_parser import generate_report
from utils import methods

from db.database import db
from db.models.user import User

dotenv.load_dotenv()

bot = telebot.TeleBot(os.getenv("BOT_TOKEN"))
bot_data = bot.get_me()

print(f'[ ] Bot successfully connected to @{bot_data.username} (id - {bot_data.id})')

db.connect()

if not User.table_exists():
    print(f'[ ] Created table for "User"')
    User.create_table()

print(f'[ ] Connected to database {db.database}')


MAX_LENGTH = 4096


def send_long_message(_bot, _chat_id, _text):
    for i in range(0, len(_text), MAX_LENGTH):
        _bot.send_message(_chat_id, _text[i:i + MAX_LENGTH])


def send_daily_report():

    report_text = asyncio.run(generate_report())

    users = User.select()

    for usr in users:
        try:
            send_long_message(bot, usr.user_id, report_text)
        except Exception as e:
            print(f"Cannot send to {usr.user_id}: {e}")


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, text="שלום! להתחלה העבודה תרשום /pass סיסמה".format(message.from_user))


@bot.message_handler(commands=['pass'])
def send_checker(message):
    args = methods.extract_arg(message.text)
    if not len(args):
        bot.reply_to(message, 'סיסמה לא נכונה')
        return
    if args[0] != os.getenv('ENTER_CODE'):
        bot.reply_to(message, 'סיסמה לא נכונה')
        return

    try:
        User.get(User.user_id == message.from_user.id)
        bot.reply_to(message, 'אתה כבר במערכת!')
        return
    except user.DoesNotExist:
        pass

    new_user = User.create(user_id=message.from_user.id)
    new_user.save()
    bot.reply_to(message, 'ברוכים הבאים! כל יום ב7 בערב אתה תקבל תמונת מצב מודיעיני.')


print('[ ] Starting polling')

scheduler = BackgroundScheduler(timezone=timezone("Asia/Jerusalem"))
scheduler.add_job(
    send_daily_report,
    trigger='cron',
    hour=1,
    minute=21
)
scheduler.start()

bot.infinity_polling()
db.close()
