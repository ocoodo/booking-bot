import texts
from aiogram import Router, F
from aiogram.types import CallbackQuery
from sqlalchemy.ext.asyncio import AsyncSession
from db.queries import add_booking, get_bookings_by_client_id, get_taken_times
from keyboards import calendar_keyboard, time_keyboard
from callbacks import Day, Time
from utils import today, is_bookable


router = Router()


@router.callback_query(F.data == 'book')
async def show_calendar(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(
        texts.CHOOSE_DATE,
        reply_markup=calendar_keyboard(today())
    )


@router.callback_query(Day.filter())
async def show_times(callback: CallbackQuery, callback_data: Day, session: AsyncSession):
    try:
        day = callback_data.value
    except ValueError:
        return await callback.message.edit_text(texts.ERR_BAD_DATA)
    taken = await get_taken_times(session, day)
    await callback.message.edit_text(
        texts.choose_time(day),
        reply_markup=time_keyboard(day, taken)
    )


@router.callback_query(Time.filter())
async def show_result(callback: CallbackQuery, callback_data: Time, session: AsyncSession):
    try:
        starts_at = callback_data.value
    except ValueError:
        return await callback.message.edit_text(texts.ERR_BAD_DATA)
    if not is_bookable(starts_at):
        return await callback.message.edit_text(texts.ERR_UNAVAILABLE)
    if not await add_booking(session, callback.from_user, starts_at):
        return await callback.message.edit_text(texts.ERR_UNAVAILABLE)
    await callback.message.edit_text(texts.booked(starts_at))


@router.callback_query(F.data == 'my')
async def show_my_bookings(callback: CallbackQuery, session: AsyncSession):
    bookings = await get_bookings_by_client_id(session, callback.from_user.id)
    if not bookings:
        return await callback.message.edit_text(texts.MY_EMPTY)
    await callback.message.edit_text(texts.my_list(bookings))
