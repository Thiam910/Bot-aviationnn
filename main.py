import telebot

# Remplace par ton token donné par BotFather
TOKEN = "8427274022:AAELBJr3nXLDFTtizVIvxOEkN-AKkrj-ypwI"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Bienvenue ! Ton bot fonctionne ✅")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, "Tu as dit : " + message.text)

bot.polling()
