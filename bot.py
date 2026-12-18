
import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))
GROUP_ID = int(os.getenv("GROUP_ID", "0"))

logging.basicConfig(
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎬 Welcome to TOMAL 24/7 CINEMA!\n\n"
        "🍿 Cinema Bot is online.\n"
        "📺 Enjoy authorized movies, dramas and music.\n\n"
        "Commands:\n"
        "/start - Start Bot\n"
        "/status - Bot Status\n"
        "/help - Help"
    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🟢 TOMAL CINEMA BOT is ONLINE!\n"
        "🎬 Bot connection is working."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎬 TOMAL CINEMA HELP\n\n"
        "/start - Start\n"
        "/status - Check Bot\n"
        "/help - Help\n\n"
        "📺 Streaming features will be configured separately."
    )

def main():
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN secret is missing")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("help", help_command))

    logging.info("TOMAL CINEMA BOT starting...")
    app.run_polling()

if __name__ == "__main__":
    main()
