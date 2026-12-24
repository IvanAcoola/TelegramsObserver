<div align="center">

# TelegramsObserver

### Daily intelligence briefings from Telegram channels

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Telegram](https://img.shields.io/badge/Telegram-Bot-26A5E4?logo=telegram&logoColor=white)](https://telegram.org/)
[![OpenAI](https://img.shields.io/badge/AI-OpenAI-412991?logo=openai&logoColor=white)](https://openai.com/)
[![License](https://img.shields.io/badge/License-see%20LICENSE-lightgrey)](LICENSE)

*Collect recent channel posts, turn them into an AI-generated report, and deliver it to subscribers each day.*

</div>

---

## ✨ What it does

TelegramsObserver monitors Telegram channels configured in `config.py`, gathers posts from the past 24 hours, and uses the analyzer in `ai/analyzer.py` to generate a concise report. Registered users receive the report automatically through the bot.

| Feature | Details |
| --- | --- |
| Channel collection | Channel usernames are grouped in `config.py` |
| Daily delivery | Scheduled for **19:28**, `Asia/Jerusalem` time |
| Subscriber access | Users register with `/pass <access code>` |
| Persistence | Peewee-backed user and report data |
| Telegram access | Bot API for delivery, Telethon for reading channel posts |

## 🚀 Get started

### Prerequisites

- Python 3.10 or newer
- A Telegram bot token from [BotFather](https://t.me/BotFather)
- Telegram API ID and API hash from [my.telegram.org](https://my.telegram.org/)
- An OpenAI API key
- A Telegram account that can access the monitored channels

### 1. Install

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Configure environment variables

Create `.env` in the project root:

```dotenv
BOT_TOKEN=your_telegram_bot_token
ENTER_CODE=your_registration_code
API_ID=your_telegram_api_id
API_HASH=your_telegram_api_hash
PHONE=+1234567890
OPENAI_API_KEY=your_openai_api_key
```

Keep this file private. Check `ai/analyzer.py` for any additional AI configuration used by the current implementation.

### 3. Choose channels

Edit `config.py` and update the channel usernames in the groups you want to monitor.

### 4. Run

```powershell
python main.py
```

On first use, Telethon may prompt for your Telegram login code and two-step verification password. It saves an authenticated session locally for future runs.

## 🤖 Bot commands

| Command | What it does |
| --- | --- |
| `/start` | Shows the registration instructions. |
| `/pass <access code>` | Registers the Telegram user to receive daily reports. |

## 🧭 Project map

```text
.
├── ai/             # AI report analyzer
├── db/             # Database connection and user model
├── logs/           # Logging and report log code
├── utils/          # Bot helper methods
├── config.py       # Channel groups
├── main.py         # Bot entry point and daily scheduler
├── news_parser.py  # Telegram collection and report orchestration
└── requirements.txt
```

## 🔐 Local data and credentials

- `.env` contains API credentials and the registration code. Do not commit it.
- `session.session` contains the Telethon account session. Treat it like a password.
- `botdata.db` is the local database file when using the repository's SQLite configuration.
- `logs/` and `bot_logs/` contain runtime logs.

The bot must keep running for scheduled delivery. The Telethon account must be able to read the channels listed in `config.py`.

## 📄 License

See [LICENSE](LICENSE).
