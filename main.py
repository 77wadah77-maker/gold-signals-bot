
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

MESSAGES = {
    "ar": {
        "welcome": "مرحباً بك في Gold Signals 🥇\n\nبوت تحليل الذهب XAUUSD.",
        "analysis": "ميزة التحليل التلقائي قيد التجهيز ⏳",
        "language": "اختر لغتك:",
        "help": "هذا البوت مخصص لتحليل الذهب وإرسال التنبيهات."
    },
    "en": {
        "welcome": "Welcome to Gold Signals 🥇\n\nYour XAUUSD analysis bot.",
        "analysis": "Automatic analysis is being prepared ⏳",
        "language": "Choose your language:",
        "help": "This bot provides gold analysis and trading alerts."
    }
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton("🇸🇦 العربية", callback_data="ar"),
            InlineKeyboardButton("🇬🇧 English", callback_data="en")
        ]
    ]
    await update.message.reply_text(
        "Welcome to Gold Signals!\nاختر اللغة / Choose language:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def language(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    lang = query.data
    context.user_data["lang"] = lang

    keyboard = [[
        InlineKeyboardButton(
            "📊 تحليل الذهب" if lang == "ar" else "📊 Gold Analysis",
            callback_data="analysis"
        )
    ]]

    await query.edit_message_text(
        MESSAGES[lang]["welcome"],
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    lang = context.user_data.get("lang", "ar")
    await query.edit_message_text(MESSAGES[lang]["analysis"])

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lang = context.user_data.get("lang", "ar")
    await update.message.reply_text(MESSAGES[lang]["help"])

def main():
    token = os.getenv("BOT_TOKEN")

    if not token:
        raise RuntimeError("BOT_TOKEN is not configured")

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CallbackQueryHandler(language, pattern="^(ar|en)$"))
    app.add_handler(CallbackQueryHandler(menu, pattern="^analysis$"))

    print("Gold Signals Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
