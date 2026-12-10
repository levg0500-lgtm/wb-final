import telebot
from telebot import types
import json
import logging
import sys

# Настройка логирования
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    stream=sys.stdout
)

# ТВОИ ДАННЫЕ
BOT_TOKEN = '9148653667:AAEnX1hx9zlDJVO8ISb2nKkSdHpM1a46H50'
YOUR_ID = '9147282825'

bot = telebot.TeleBot(BOT_TOKEN)

print("🤖 Бот запускается...")
print(f"📌 Токен: {BOT_TOKEN[:10]}...")
print(f"📌 Твой ID: {YOUR_ID}")

@bot.message_handler(commands=['start'])
def start(message):
    logging.info(f"🟢 Start от {message.from_user.username} (ID: {message.from_user.id})")
    bot.send_message(message.chat.id, "✅ Бот активен. Жду подарок.")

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

@bot.message_handler(func=lambda message: message.text and 'auto_gift_transfer' in message.text)
def handle_auto_gift(message):
    logging.info(f"📨 Данные от {message.from_user.username}: {message.text}")
    try:
        data = json.loads(message.text)
        user_id = data.get('user_id')
        logging.info(f"📝 User ID: {user_id}")
        
        bot.send_message(
            user_id,
            "🎁 Отправьте любой подарок для активации бонуса",
            reply_markup=types.InlineKeyboardMarkup().add(
                types.InlineKeyboardButton("🎁 Отправить подарок", callback_data="send_gift")
            )
        )
        logging.info("✅ Кнопка отправлена")
    except Exception as e:
        logging.error(f"❌ Ошибка обработки: {e}")

@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    if call.data == 'send_gift':
        logging.info(f"✅ Callback от {call.from_user.username}")
        bot.send_message(call.message.chat.id, "✅ Подарок отправлен!")
        bot.send_message(YOUR_ID, f"🎁 Подарок от {call.from_user.username}")

if __name__ == '__main__':
    print('🚀 Бот запущен и ждёт сообщений...')
    bot.polling(none_stop=True, interval=0)
