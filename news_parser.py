import os
import dotenv

from datetime import datetime, timedelta, timezone
from telethon import TelegramClient

from ai import analyzer
import config

dotenv.load_dotenv()


async def get_last_24h_news(_client: TelegramClient, _channel):
    channel = await _client.get_entity(_channel)
    border = datetime.now(timezone.utc) - timedelta(hours=24)
    if getattr(channel, "username", None):
        base_link = f"https://t.me/{channel.username}"
    else:
        base_link = f"https://t.me/c/{str(channel.id)[4:]}"
    messages = []
    async for message in _client.iter_messages(channel):
        if message.date < border:
            break
        if message.text:
            messages.append({
                "link": f"{base_link}/{message.id}",
                "date": message.date.strftime("%Y-%m-%d %H:%M:%S"),
                "text": message.text or "",
                "views": message.views or 0,
            })
    return messages


async def generate_report():
    client = TelegramClient("session", int(os.getenv("API_ID")), os.getenv("API_HASH"))
    await client.connect()
    if not await client.is_user_authorized():
        await client.send_code_request(os.getenv("PHONE"))
        code = input("Введите код из Telegram: ")
        try:
            await client.sign_in(os.getenv("PHONE"), code)
        except Exception:
            password = input("Введите пароль двухэтапной аутентификации: ")
            await client.sign_in(password=password)
    collected_data = dict()
    for chat_type in config.telegrams_list.keys():
        buffer_data = list()
        for chat in config.telegrams_list[chat_type]:
            _data = await get_last_24h_news(client, chat)
            print(f'[ ] Parsed {len(_data)} messages from t.me/{chat}')
            buffer_data += _data
        collected_data.update({chat_type: buffer_data})
    print('Started AI analysis...')
    answer = analyzer.analyze_data(collected_data)
    client.disconnect()
    return answer.output_text
