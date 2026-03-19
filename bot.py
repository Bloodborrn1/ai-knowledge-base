import asyncio
import httpx
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from config import settings

API_URL = "http://localhost:8001/chat"

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text

    # Показываем что бот печатает
    await update.message.chat.send_action("typing")

    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                API_URL,
                json={"message": user_message},
                timeout=30.0
            )
            data = response.json()
            answer = data["response"]
    except Exception as e:
        answer = f"Ошибка: {e}"

    await update.message.reply_text(answer)

def main():
    app = ApplicationBuilder().token(settings.bot_token).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Бот запущен...")
    app.run_polling()

if __name__ == "__main__":
    main()
