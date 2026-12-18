import telebot
import os
from database import init_db, save_psy_request
from config import KEY
from logic import generate_image
from telebot import types
BOT_TOKEN = KEY
bot = telebot.TeleBot(BOT_TOKEN)

init_db()
states = {}
QUESTIONS = [
    "Как ты себя чувствуешь сейчас?",
    "Что тебя беспокоит?",
    "Опиши место, где тебе спокойно.",
    "Какой образ приходит в голову о будущем?",
    "Какая у тебя сейчас главная цель?"
]

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    states[user_id] = {"step": "age", "answers": []}
    bot.send_message(user_id, "Привет! Это бот для создания арта с визуализацией твоих эмоций и состояния. Чтобы начать, скажи, сколько тебе лет? (цифра)")

@bot.message_handler(content_types=['text'])
def handle(message):
    user_id = message.from_user.id
    text = message.text.strip()
    if user_id not in states:
        bot.send_message(user_id, "Нажми /start, чтобы начать.")
        return
    st = states[user_id]
    step = st["step"]
    if step == "age":
        if not text.isdigit():
            bot.send_message(user_id, "Нужно число. Сколько тебе лет?")
            return
        st["age"] = int(text)
        st["step"] = "name"
        bot.send_message(user_id, "Как тебя зовут?")
        return
    if step == "name":
        st["name"] = text
        st["step"] = 0
        bot.send_message(user_id, f"Приятно познакомиться, {text}!\n\nВопрос 1/5: {QUESTIONS[0]}")
        return
    if isinstance(step, int):
        st["answers"].append(text)
        next_index = step + 1

        if next_index < 5:
                    st["step"] = next_index
                    bot.send_message(
                        user_id,
                        f"Вопрос {next_index + 1}/5: {QUESTIONS[next_index]}",
                    )
                    return

        bot.send_message(user_id, "Спасибо! Собираю инфографику, подожди...")
        prompt = (
            "A beautiful 5-panel visual mind map collage, flat vector illustration style. "
            "NO text, NO letters, NO words, NO numbers, NO typography, NO realistic human faces. "
            "Center has an empty soft glowing circle. "
            "Around it 5 vibrant illustrated panels connected by thin lines: "
            f"1) blue panel representing mood with abstract soft waves and colors: {st['answers'][0]}. "
            f"2) yellow panel representing anxiety with dark clouds and sharp abstract lines: {st['answers'][1]}. "
            f"3) green panel representing a safe place with a cozy house, trees and warm light: {st['answers'][2]}. "
            f"4) purple panel representing the future with a winding road and starry horizon: {st['answers'][3]}. "
            f"5) pink panel representing a goal with a bright blooming flower on a mountain peak: {st['answers'][4]}. "
            "Clean pastel palette, modern UI dashboard layout, minimalistic vector art, soft shadows."
        )

        img_path = None
        try:
            img_path = generate_image(prompt=prompt)
        except Exception as e:
            print("Ошибка генерации:", e)

        if img_path and os.path.exists(img_path):
            try:
                with open(img_path, "rb") as photo:
                    bot.send_photo(user_id, photo, caption="Твоя инфографика готова!")
            except Exception as e:
                print("Ошибка отправки фото:", e)
                bot.send_message(user_id, "Картинка собралась, но не отправилась в Telegram.")
        else:
            bot.send_message(user_id, "Не получилось сделать инфографику, попробуй позже.")

        try:
            save_psy_request(
                user_id=user_id,
                age=st["age"],
                fullname=st["name"],
                q1=st["answers"][0],
                q2=st["answers"][1],
                q3=st["answers"][2],
                q4=st["answers"][3],
                q5=st["answers"][4],
            )
        except Exception as e:
            print("Ошибка сохранения в БД:", e)

        del states[user_id]

bot.infinity_polling()