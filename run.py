import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

from flow import StockFlow

# Load environment variables from .env file
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 Bot is running!\nUse /stocks to get prices")

# /stocks command → runs your PocketFlow
async def stocks(update: Update, context: ContextTypes.DEFAULT_TYPE):
    flow = StockFlow()
    message = flow.run_flow()

    await update.message.reply_text(message)

def main():
    if not BOT_TOKEN:
        print("Error: BOT_TOKEN environment variable not set")
        return
        
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("stocks", stocks))

    print("Bot running...")
    app.run_polling()

if __name__ == "__main__":
    main()