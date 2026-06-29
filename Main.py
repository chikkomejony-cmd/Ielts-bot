import os
import telebot
from flask import Flask
from threading import Thread

# 1. Telegram bot tokenni sozlash
# GitHub'ga kodni yuklagach, tokenni Render panelida xavfsiz kiritasiz!
BOT_TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)

# 2. Render uchun kichik Web Server (Uxlab qolmaslik uchun)
app = Flask('')

@app.route('/')
def home():
    return "Bot muvaffaqiyatli ishlayapti va uyg'oq!"

def run():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

def keep_alive():
    t = Thread(target=run)
    t.start()

# 3. Botning buyruqlari (Commands)
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Salom! Men Render'da 24/7 ishlaydigan IELTS botman.")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"Siz yozdingiz: {message.text}")

# 4. Botni ishga tushirish
if __name__ == "__main__":
    if not BOT_TOKEN:
        print("Xatolik: BOT_TOKEN topilmadi! Render'da Environment Variables qismini tekshiring.")
    else:
        keep_alive() # Veb-serverni fonda yoqish
        print("Bot ishga tushdi...")
        bot.infinity_polling()
      
