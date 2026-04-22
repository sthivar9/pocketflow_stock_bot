# Stock Price Telegram Bot

A Telegram bot that fetches real-time Indian stock prices using the yfinance library.

## Features

- Fetches stock prices for Indian stocks (NSE)
- Simple Telegram bot interface
- Built with PocketFlow for workflow management
- Configurable stock list via JSON

## Setup

1. Clone the repository:
```bash
git clone <your-repo-url>
cd <repo-name>
```

2. Create a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file with your bot token:
```
BOT_TOKEN=your_telegram_bot_token_here
```

5. Update the stock list in `stocks.json` if needed.

6. Run the bot:
```bash
python run.py
```

## Usage

- `/start` - Start the bot
- `/stocks` - Get current stock prices

## Configuration

Edit `stocks.json` to modify which stocks to track:
```json
{
  "stocks": ["ICICIBANK", "INFY", "RELIANCE", "NTPC"]
}
```

## Dependencies

- `pocketflow` - Workflow management
- `python-telegram-bot` - Telegram bot API
- `yfinance` - Stock data fetching
- `requests` - HTTP requests