from apscheduler.schedulers.background import BackgroundScheduler
from database import get_all_users
from utils import calculate_numbers
from datetime import datetime
import asyncio

def send_daily_messages(bot):
    async def task():
        users = get_all_users()
        for user_id, birth_date in users:
            year, month, day = calculate_numbers(birth_date)
            text = f"🌞 Сегодня:\nЛичный год: {year}\nЛичный месяц: {month}\nЛичный день: {day}"
            try:
                await bot.send_message(user_id, text)
            except:
                continue

    scheduler = BackgroundScheduler(timezone="Asia/Almaty")
    scheduler.add_job(lambda: asyncio.create_task(task()), "cron", hour=7, minute=0)
    scheduler.start()

def start_scheduler(bot):
    import asyncio
    asyncio.get_event_loop().create_task(run_scheduler(bot))

async def run_scheduler(bot):
    send_daily_messages(bot)