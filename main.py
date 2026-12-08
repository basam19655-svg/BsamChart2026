
import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "مرحباً بك في Bsam Chart 📊\n"
        "أرسل صورة الشارت وسأساعدك في تحليلها.\n\n"
        "التحليل يشمل الاتجاه والدعم والمقاومة."
    )

async def analyze(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "تم استلام صورة الشارت 📊\n\n"
        "أحتاج إلى ربط محرك الذكاء الاصطناعي لتحليل الصورة.\n"
        "لم يتم إصدار إشارة تداول بعد."
    )

def main():
    if not TOKEN:
        raise ValueError("TELEGRAM_BOT_TOKEN غير مضبوط")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.PHOTO, analyze))
    app.run_polling()

if __name__ == "__main__":
    main()
