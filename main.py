import os
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import Message
import asyncio

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

logging.basicConfig(level=logging.INFO)
bot = Bot(token=TOKEN)
dp = Dispatcher()

# Conversion logic based on triggers
# Define your triggers and mapping here
TRIGGERS = {
    "+": 1,
    "-": -1
}

@dp.message()
async def handle_message(message: Message):
    text = message.text.strip()
    if not text:
        return

    # Count only leading trigger
    if text[0] in TRIGGERS:
        value = TRIGGERS[text[0]]
        await message.answer(f"Converted value: {value}")
