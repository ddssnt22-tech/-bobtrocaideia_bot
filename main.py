# -bobtrocaideia_bot
import telebot
import os
import requests
from flask import Flask
from threading import Thread

TOKEN = os.environ.get("TOKEN")
GEMINI_KEY = os.environ.get("GEMINI_KEY")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@app.route('/')
def home():
    return "Vitoria online!"

@bot.message_handler(func=lambda m: True)
def responde(m):
    try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={GEMINI_KEY}"
        dados = {"contents": [{"parts": [{"text": f"Você é a Vitória, uma amiga simpática e divertida. Responda de forma curta e legal: {m.text}"}]}]}
        r = requests.post(url, json=dados, timeout=30)
        resposta = r.json()["candidates"][0]["content"]["parts"][0]["text"]
        bot.reply_to(m, resposta)
    except:
        bot.reply_to(m, "Opa, deu um bugzinho na minha cabeça, tenta de novo!")

def roda():
    bot.polling()
Thread(target=roda).start()
