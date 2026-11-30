from aiogram import Router, F
from aiogram.types import CallbackQuery
from sqlalchemy.ext.asyncio import AsyncSession
from db.queries import add_booking, get_bookings_by_client_id
from keyboards import calendar_keyboard, time_keyboard
from callbacks import Day, Time
from utils import today, is_bookable


router = Router()


@router.callback_query(F.data == 'book')
async def show_calendar(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(
        "Выберите дату:",
        reply_markup=calendar_keyboard(today())
    )


@router.callback_query(Day.filter())
async def show_times(callback: CallbackQuery, callback_data: Day):
    try:
        day = callback_data.value
    except ValueError:
        return await callback.message.edit_text("Неверный формат")
    await callback.message.edit_text(
        "Выберите время:",
        reply_markup=time_keyboard(day)
    )


@router.callback_query(Time.filter())
async def show_result(callback: CallbackQuery, callback_data: Time, session: AsyncSession):
    try:
        time = callback_data.value
    except ValueError:
        return await callback.message.edit_text("Неверный формат")
    if not is_bookable(time):
        return await callback.message.edit_text("Не подходящее время")
    await add_booking(session, callback.from_user, time)
    await callback.message.edit_text(
        f"✅Готово. \n{callback_data.value: %d/%m/%Y %H:%M}"
    )


@router.callback_query(F.data == 'my')
async def show_my_bookings(callback: CallbackQuery, session: AsyncSession):
    bookings = await get_bookings_by_client_id(session, callback.from_user.id)
    text = f"Записей {len(bookings)}\n" + ''.join(
        f"\n{b.starts_at:%d/%m/%Y %H:%M}" for b in bookings
    )
    await callback.message.edit_text(text)
