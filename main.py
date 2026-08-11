from dotenv import load_dotenv
import os
import telebot

load_dotenv()

api_token = os.getenv("BOT_TOKEN")

if api_token is None:
    raise ValueError("BOT_TOKEN environment variable is not set.")

bot = telebot.TeleBot(api_token)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
	bot.reply_to(message, "Howdy, how are you doing?")

@bot.message_handler(commands=['id'])
def show_id(message):
	bot.reply_to(message, f"user_id : {message.from_user.id} \nchat_id : {message.chat.id}")
	

@bot.message_handler(commands = ['about'])
def show_about(message):
	bot.reply_to(message,"This is a personal assistant bot capable of automating everyday tasks for you.\n to see all the usefull commands please use /help")


@bot.message_handler(func=lambda m: True)
def echo_all(message):
	bot.reply_to(message, message.text)

print("bot running...")

bot.infinity_polling()


