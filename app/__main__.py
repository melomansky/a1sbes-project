import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from app.handlers import start  # Импортируем наш модуль

load_dotenv()


async def main() -> None:
    dp = Dispatcher()
    # Подключаем роутер со всеми хэндлерами из файла start.py [1]
    dp.include_router(start.router)

    bot = Bot(
        token=os.getenv("BOT_TOKEN"),
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
