import telebot
import time

# ඔයාගේ බොට් ටෝකන් එක
API_TOKEN = '8732048343:AAEFziDBrcvpkLonZ0k5g2-ZKEHz56c7bIA'
bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Menula Boss, මම දැන් Life Time Online! 🛡️")

@bot.message_handler(commands=['photo'])
def send_photo_msg(message):
    bot.reply_to(message, "APK එක වැඩ නම් විතරයි ෆොටෝ එකක් ගන්න පුළුවන්.")

while True:
    try:
        bot.polling(none_stop=True)
    except Exception as e:
        time.sleep(15)
