from telebot import telebot
from config import TOKEN
from logic import *
import os


bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, "Привет, Я Бот, который умеет генерировать картинки")

@bot.message_handler(func=lambda message:True)
def generate_image(message):
    prompt = message.text
    bot.reply_to(message, "Генерирую картинку..")
    image_path = download_image(prompt)
    with open(image_path, "rb") as photo:
        bot.send_photo(message.chat.id, photo)
        os.remove(image_path)

if __name__ == "__main__":
    bot.polling()
