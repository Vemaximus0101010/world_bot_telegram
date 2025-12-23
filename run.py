import asyncio
import logging
import sys
from os import getenv

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import Message

from handlers import rt

# Хэндлеры (Диспечер или Роутер)

dp = Dispatcher()

async def main() -> None:
    dp.include_router(rt)
    bot = Bot(token='8051473507:AAGo0j8EeHocW-5ZFXUnzb5K_Jdspd-5ZLw', default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)


# Запуск программы
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
