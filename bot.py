import logging
from aiogram import Bot, Dispatcher, executor, types
from dotenv import load_dotenv
import os

from database import init_db, save_user
from scheduler import start_scheduler

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)
logging.basicConfig(level=logging.INFO)

@dp.message_handler(commands=["start"])
async def start_handler(message: types.Message):
    await message.answer("Привет! Напиши свою дату рождения в формате ДД.ММ.ГГГГ")

@dp.message_handler(regexp=r"\d{2}\.\d{2}\.\d{4}")
async def birthdate_handler(message: types.Message):
    birth_date = message.text.strip()
    user_id = message.from_user.id
    save_user(user_id, birth_date)
    await message.answer("Спасибо! Я буду каждый день присылать твои личные числа ✨")

if __name__ == "__main__":
    init_db()
    start_scheduler(bot)
    executor.start_polling(dp)