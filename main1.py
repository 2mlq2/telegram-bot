from telebot import TeleBot

bot = TeleBot("ضع التوكن هنا")

@bot.message_handler(commands=['start'])
def welcome(message):
    bot.reply_to(message, "أهلاً بك يا عبد الملك! 👋")

bot.polling()