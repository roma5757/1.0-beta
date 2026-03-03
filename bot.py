import os
import random
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.getenv("TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))

WORDS = ["арбуз", "машина", "программист", "самолет", "телефон"]

current_word = random.choice(WORDS)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Я загадал слово! Попробуй угадать 👀")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global current_word
    
    user_guess = update.message.text.lower()
    username = update.message.from_user.username

    if user_guess == current_word:
        await update.message.reply_text("🎉 Ты угадал слово!")
        
        await context.bot.send_message(
            chat_id=ADMIN_ID,
            text=f"Пользователь @{username} угадал слово: {current_word}"
        )
        
        current_word = random.choice(WORDS)
    else:
        await update.message.reply_text("❌ Неправильно, попробуй ещё.")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

app.run_polling()