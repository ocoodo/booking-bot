import html
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart
from keyboards import main_menu_keyboard


router = Router()


@router.message(CommandStart())
async def start(message: Message):
    name = html.escape(message.from_user.full_name)
    await message.answer(
        (
            f"<b>👋 Привет, {name}.</b>\n\n"
            "Я бот для записи на услуги"
        ),
        reply_markup=main_menu_keyboard()
    )


@router.callback_query(F.data == 'noop')
async def do_nothing(callback: CallbackQuery):
    await callback.answer()
