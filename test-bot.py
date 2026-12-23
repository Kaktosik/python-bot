import asyncio
import logging

from aiogram import Bot, Dispatcher, F, Router
from aiogram.filters import Command
from aiogram.types import Message

logging.basicConfig(level=logging.INFO)

# Токен лучше хранить в переменной окружения BOT_TOKEN, а не в коде.
# file_id стикера, который отправляется на "six seven". Замени на свой.
SIX_SEVEN_STICKER_ID = "CAACAgIAAxkBAAMZavNtVuklRGVtJDLQdhR4NgVdYkUAAuazAAKkZ5FIzyEJxpIkBgY9BA"

dp = Dispatcher()


@dp.message(Command("start"))
async def send_welcome(message: Message):
    await message.answer(f"Привет, {message.from_user.first_name}!",
                         reply_markup=kb.main)


@dp.message(Command("hi"))
async def send_hi(message: Message):
    await message.answer(f"Привет, как ты?")


@dp.message(F.text.lower().contains("six seven"))
async def send_six_seven(message: Message):
    if not SIX_SEVEN_STICKER_ID:
        await message.answer(f"{send_six_seven.__doc__}")
        return
    await message.answer_sticker('CAACAgIAAxkBAAMZavNtVuklRGVtJDLQdhR4NgVdYkUAAuazAAKkZ5FIzyEJxpIkBgY9BA')


@dp.message(F.text == 'сикс севен')
async def send_six_seven(message: Message):
    await message.answer(f'hello girl!')

@dp.message(F.text.lower().contains("count"))
async def send_count(message: Message):
    count = await counter_handler(message)
    await message.answer(f"{count}")

@dp.message(F.sticker)
async def send_sticker(message: Message):
    await message.answer(f'ID стикера: {message.sticker.file_id}')

async def main():
    bot = Bot(token=BOT_TOKEN)
    await dp.start_polling(bot, drop_pending_updates=True)
