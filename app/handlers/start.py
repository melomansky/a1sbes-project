from aiogram import Router, html
from aiogram.filters import CommandStart
from aiogram.types import Message

router = Router()  # Создаем роутер для этого модуля [2]


@router.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    await message.answer(
        f"Привет, {html.bold(message.from_user.full_name)}! Теперь я работаю через роутеры."
    )
