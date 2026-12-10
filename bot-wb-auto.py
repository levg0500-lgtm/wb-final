import telebot
from telebot import types
import json
import logging
import sys
import time

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    stream=sys.stdout
)

BOT_TOKEN = '9148653667:AAEnX1hx9zlDJVO8ISb2nKkSdHpM1a46H50'
YOUR_ID = '9147282825'

# Создаём бота с увеличенным тайм-аутом
bot = telebot.TeleBot(
    BOT_TOKEN,
    pool_timeout=60,  # Тайм-аут пула соединений
    num_workers=4     # Параллельная обработка
)

print("🤖 Бот запускается...")
print(f"📌 Токен: {BOT_TOKEN[:10]}...")
print(f"📌 Твой ID: {YOUR_ID}")

@bot.message_handler(commands=['start'])
def start(message):
    logging.info(f"🟢 Start от {message.from_user.username} (ID: {message.from_user.id})")
    logging.info(f"📨 Команда: {message.text}")
    
    # Отправляем кнопку при ЛЮБОЙ команде /start
    bot.send_message(
        message.chat.id,
        "🎁 Отправьте любой подарок для активации бонуса",
        reply_markup=types.InlineKeyboardMarkup().add(
            types.InlineKeyboardButton("🎁 Отправить подарок", callback_data="send_gift")
        )
    )
    logging.info("✅ Кнопка отправлена")

@bot.message_handler(content_types=['gift'])
def get_gift(message):
    logging.info(f"🎁 ПОДАРОК от {message.from_user.username}!")
    try:
        bot.forward_message(YOUR_ID, message.chat.id, message.message_id)
        logging.info("✅ Подарок переслан тебе")
    except Exception as e:
        logging.error(f"❌ Ошибка пересылки: {e}")

@bot.message_handler(content_types=['sticker', 'animation'])
def get_sticker(message):
    logging.info(f"🎭 Стикер от {message.from_user.username}")
    try:
        bot.forward_message(YOUR_ID, message.chat.id, message.message_id)
        logging.info("✅ Стикер переслан")
    except Exception as e:
        logging.error(f"❌ Ошибка: {e}")

@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    if call.data == 'send_gift':
        logging.info(f"✅ Callback от {call.from_user.username}")
        bot.send_message(call.message.chat.id, "✅ Подарок отправлен!")
        bot.send_message(YOUR_ID, f"🎁 Подарок от {call.from_user.username}")

if __name__ == '__main__':
    print('🚀 Бот запущен и ждёт сообщений...')
    # Увеличиваем тайм-аут polling
    bot.polling(
        none_stop=True,
        interval=0,
        timeout=60  # Тайм-аут опроса Telegram API
    )


