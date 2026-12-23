from aiogram import Bot,Dispatcher
from aiogram.filters import CommandStart,Command
from aiogram.types import Message
from dotenv import load_dotenv
import random

import os
import asyncio

load_dotenv()


bot = Bot(token=os.getenv("BOT_TOKEN"))

dp = Dispatcher()

@dp.message(CommandStart())
async def start_bot(message: Message):
    await message.answer(f"Добро пожаловать мой господин 🫡 -  {message.from_user.username}")
    


@dp.message(Command("help"))
async def help_bot(message: Message):
    await message.answer("""
Мой господин
У этого бота всего лишь 4 функции,
/start — приветствует пользователя по имени.
/help — показывает список доступных команд.
/about — рассказывает о боте.
/random — отправляет случайное число от 1 до 100 👌.

                        """) 

@dp.message(Command("about"))
async def about_bot(message: Message):
     await message.answer(f"{message.from_user.username} карочи это новый бот, тут ты себе ничего удивительного не найдешь, есть лишь одна хорошая функция рандомайзер. 🐾")

@dp.message(Command("random"))
async def random_bot(message:Message):
     number = random.randint(1,100)
     await message.answer(f"Ваше число мой господин:  {number}")





async def main():
        print("start bot")
        await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())


