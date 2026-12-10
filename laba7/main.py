import os
import telebot
from dotenv import load_dotenv

# Завантажуємо змінні з файлу .env
env_path = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(env_path)

BOT_TOKEN = os.getenv("BOT_TOKEN")
echo_bot = telebot.TeleBot(BOT_TOKEN)


# Обробник команди /start
@echo_bot.message_handler(commands=["start"])
def send_welcome(message):
    echo_bot.reply_to(
        message, "Привіт! Я ехо-бот. Напиши мені щось, і я повторю."
    )


# Захищений обробник для тексту та медіа
@echo_bot.message_handler(
    content_types=[
        "text",
        "photo",
        "sticker",
        "voice",
        "document",
        "audio",
        "video",
    ]
)
def echo_all_messages(message):
    try:
        if message.text:
            echo_bot.send_message(message.chat.id, message.text)
        else:
            echo_bot.send_message(
                message.chat.id, "Я вмію повторювати лише текст!"
            )
    except Exception as error:
        print(f"Виникла помилка: {error}")


# Обов'язкова точка входу
if __name__ == "__main__":
    print("Бот запущений...")
    echo_bot.infinity_polling()