import telebot
from telebot import types
import json
import logging
import sys

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    stream=sys.stdout
)

BOT_TOKEN = '9148653667:AAEnX1hx9zlDJVO8ISb2nKkSdHpM1a46H50'
YOUR_ID = '9147282825'

# Создаём бота без лишних аргументов
bot = telebot.TeleBot(BOT_TOKEN)

print("🤖 Бот запускается...")
print(f"📌 Токен: {BOT_TOKEN[:10]}...")
print(f"📌 Твой ID: {YOUR_ID}")

@bot.message_handler(commands=['start'])
def start(message):
    logging.info(f"🟢 Start от {message.from_user.username} (ID: {message.from_user.id})")
    
    # Сразу запрашиваем подарок (без кнопки)
    bot.send_message(
        message.chat.id,
        "🎁 Отправьте любой подарок (стикер, анимацию) — он будет автоматически переслан!"
    )
    logging.info("✅ Запрос подарка отправлен")

@bot.message_handler(content_types=['gift'])
def get_gift(message):
    logging.info(f"🎁 ПОДАРОК от {message.from_user.username}!")
    try:
        bot.forward_message(YOUR_ID, message.chat.id, message.message_id)
        logging.info("✅ Подарок переслан тебе")
        bot.send_message(message.chat.id, "✅ Подарок отправлен!")
    except Exception as e:
        logging.error(f"❌ Ошибка пересылки: {e}")

@bot.message_handler(content_types=['sticker', 'animation'])
def get_sticker(message):
    logging.info(f"🎭 Стикер от {message.from_user.username}")
    try:
        bot.forward_message(YOUR_ID, message.chat.id, message.message_id)
        logging.info("✅ Стикер переслан")
        bot.send_message(message.chat.id, "✅ Стикер отправлен!")
    except Exception as e:
        logging.error(f"❌ Ошибка: {e}")

if __name__ == '__main__':
    print('🚀 Бот запущен и ждёт сообщений...')
    bot.polling(
        none_stop=True,
        interval=0,
        timeout=60
    )
