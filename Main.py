import os
import asyncio
from telegram import ChatPermissions
from telegram.ext import Application
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from pytz import timezone

TOKEN = os.getenv("TOKEN")
GROUP_ID = -1001234567890  # replace with your group id

TZ = timezone("Asia/Baghdad")

OPEN = ChatPermissions(can_send_messages=True)
CLOSE = ChatPermissions(can_send_messages=False)

async def open_group(app):
    await app.bot.set_chat_permissions(GROUP_ID, OPEN)

async def close_group(app):
    await app.bot.set_chat_permissions(GROUP_ID, CLOSE)

async def main():
    app = Application.builder().token(TOKEN).build()

    scheduler = AsyncIOScheduler(timezone=TZ)
    scheduler.add_job(open_group, "cron", hour=8, minute=0, args=[app])
    scheduler.add_job(close_group, "cron", hour=21, minute=0, args=[app])
    scheduler.start()

    await app.run_polling()

if __name__ == "__main__":
    asyncio.run(main())
