from google import genai
import telebot

AI_API_KEY="AIzaSyCcG3pcG64FLI4v7jw0M6OPgUa1K78fmUo"
BOT_TOKEN=""

client=genai.Client(api_key=AI_API_KEY)
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start_massege(message):
    bot.reply_to(message,"salom,Faridbek yaratgan AI botiga hush kelibsiz!")


@bot.message_handler(func=lambda message:True)
def echo_all(message):
    try:
        response = client.models.generate_content(
            model="genini-2.0-flash",
            contents=message.text
        )

        if response.text:
            text = response.text.strip()
        else:
            text = "Javobingiz topilmadi."

        bot.reply_to(message,text)

    except Exception as e:
        bot.reply_to(message,f"xatolik yuz berdi: {e}")
print("dastur ishga tushdi")
bot.polling(none_stop=True)