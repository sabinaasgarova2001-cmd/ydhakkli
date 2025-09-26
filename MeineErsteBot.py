import os
from dotenv import load_dotenv
import telebot
from openai import OpenAI

load_dotenv()  # .env faylını oxuyur
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")

bot = telebot.TeleBot(TELEGRAM_TOKEN)
client = OpenAI(api_key=OPENAI_API_KEY)


# İstifadəçi hər mesaj yazanda cavab verəcək
@bot.message_handler(func=lambda message: True)
def chat_with_gpt(message):
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",  # ChatGPT modeli
            messages=[
                {"role": "system", "content": "Sən ağıllı bir Telegram köməkçisisən."},
                {"role": "user", "content": message.text}
            ]
        )
        answer = response.choices[0].message.content
        bot.reply_to(message, answer)
    except Exception as e:
        bot.reply_to(message, f"Xəta baş verdi: {str(e)}")

print("🤖 Bot işə düşdü...")
bot.polling()
