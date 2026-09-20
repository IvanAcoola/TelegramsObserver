import dotenv
dotenv.load_dotenv()

import asyncio
import os
import telebot
from apscheduler.schedulers.background import BackgroundScheduler
from pytz import timezone

from logs.reportLog import ReportLog
from news_parser import generate_report
from utils import methods
from globals import logger

from db.database import db
from db.models.user import User

bot = telebot.TeleBot(os.getenv("BOT_TOKEN"))
bot_data = bot.get_me()

logger.print_log(f'Bot successfully connected to @{bot_data.username} (id - {bot_data.id})')

db.connect()

if not User.table_exists():
    logger.print_log('Created table for \"User\"')
    User.create_table()

logger.print_log(f'Connected to database {db.database}')


MAX_LENGTH = 4096


def send_long_message(_bot, _chat_id, _text):
    for i in range(0, len(_text), MAX_LENGTH):
        _bot.send_message(_chat_id, _text[i:i + MAX_LENGTH], parse_mode="MarkdownV2", disable_web_page_preview=True)


def send_daily_report():
    report_text = asyncio.run(generate_report())
    ReportLog(_text=report_text).save()
    users = User.select()
    for usr in users:
        try:
            send_long_message(bot, usr.user_id, report_text)
            logger.print_log(f"Sended report to {usr.user_id}")
        except Exception as e:
            logger.print_log(f"Cannot send to {usr.user_id}: {e}")


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, text="*שלום\!* להתחלה העבודה תרשום\n"
                                           ">/pass סיסמה ".format(message.from_user), parse_mode="MarkdownV2")

# DEBUG
# @bot.message_handler(commands=['test'])
# def test(message):
#     send_daily_report()
#     # bot.send_message(
#     #     message.chat.id,
#     #     "> 234",
#     #     parse_mode="MarkdownV2"
#     # )
# DEBUG /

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
    except User.DoesNotExist:
        pass

    new_user = User.create(user_id=message.from_user.id)
    new_user.save()
    bot.reply_to(message, 'ברוכים הבאים! כל יום ב19:30 אתה תקבל תמונת מצב מודיעיני.')


logger.print_log('Starting polling')

scheduler = BackgroundScheduler(timezone=timezone("Asia/Jerusalem"))
scheduler.add_job(
    send_daily_report,
    trigger='cron',
    hour=19,
    minute=28
)
scheduler.start()

bot.infinity_polling()
db.close()
