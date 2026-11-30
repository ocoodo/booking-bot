import html
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from sqlalchemy.ext.asyncio import AsyncSession
from keyboards import admin_menu_keyboard, calendar_keyboard
from callbacks import AdminDay
from settings import settings
from utils import today
from db.queries import get_bookings_by_day


router = Router()
router.message.filter(F.from_user.id == settings.admin_id)
router.callback_query.filter(F.from_user.id == settings.admin_id)


@router.message(Command('admin'))
async def admin_menu(message: Message):
    await message.answer(
        "Админ-панель",
        reply_markup=admin_menu_keyboard()
    )


@router.callback_query(F.data == 'admin:today')
async def show_quick_day(callback: CallbackQuery, session: AsyncSession):
    await _show_day(callback, session, today())


@router.callback_query(F.data == 'admin:pick')
async def show_calendar(callback: CallbackQuery):
    await callback.message.edit_text(
        "Выберите дату:",
        reply_markup=calendar_keyboard(today(), AdminDay)
    )

@router.callback_query(AdminDay.filter())
async def show_picked_day(callback: CallbackQuery, callback_data: AdminDay, session: AsyncSession):
    try:
        day = callback_data.value
    except ValueError:
        return await callback.message.edit_text("Неверный формат")
    await _show_day(callback, session, day)


async def _show_day(callback, session, day):
    bookings = await get_bookings_by_day(session, day)
    text = f"{day:%d/%m/%Y}: записей {len(bookings)}\n" + ''.join(
       f"\n{b.starts_at: %H:%M} {html.escape(b.client.name)}" for b in bookings
    )
    await callback.message.edit_text(text)
