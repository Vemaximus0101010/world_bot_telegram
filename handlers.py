from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

rt = Router()

@rt.message(CommandStart())
async def start(message: Message):
    await message.answer(f'Привет, я эксперементальный бот, нацеленный на изучение новых слов и проверки словарного запаса.'
                         f'Доступные команды:\n/start')
