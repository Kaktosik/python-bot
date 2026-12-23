import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message

logging.basicConfig(level=logging.INFO)

SIX_SEVEN_STICKER_ID = "CAACAgIAAxkBAAMZavNtVuklRGVtJDLQdhR4NgVdYkUAAuazAAKkZ5FIzyEJxpIkBgY9BA"

dp = Dispatcher()


@dp.message(Command("start"))
async def send_welcome(message: Message):
    await message.answer(f"Привет, {message.from_user.first_name}!")


@dp.message(Command("hi"))
async def send_hi(message: Message):
    await message.answer("Привет, как ты?")


@dp.message(F.text.lower().contains("six seven"))
async def send_six_seven(message: Message):
    await message.answer_sticker(SIX_SEVEN_STICKER_ID)


@dp.message(F.text == "сикс севен")
async def send_six_seven_ru(message: Message):
    await message.answer("hello girl!")


@dp.message(F.sticker)
async def send_sticker(message: Message):
    await message.answer(f"ID стикера: {message.sticker.file_id}")


async def main():
    bot = Bot(token=os.environ["BOT_TOKEN"])
    await dp.start_polling(bot, drop_pending_updates=True)


if __name__ == "__main__":
    asyncio.run(main())
