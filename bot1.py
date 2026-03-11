import telebot
import os
from flask import Flask
import threading

TOKEN = os.environ.get('TOKEN')
if not TOKEN:
    raise ValueError("❌ Нет токена!")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "✅ Бот работает! Версия без БД")

@app.route('/')
def home():
    return "Бот жив!"

def run_bot():
    print("🤖 Бот запущен")
    bot.infinity_polling()

if __name__ == '__main__':
    thread = threading.Thread(target=run_bot, daemon=True)
    thread.start()
    
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)