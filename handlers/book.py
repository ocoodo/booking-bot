import texts
from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.exceptions import TelegramForbiddenError
from sqlalchemy.ext.asyncio import AsyncSession
from db.queries import add_booking, get_bookings_by_client_id, get_taken_times, delete_booking
from keyboards import calendar_keyboard, time_keyboard, my_bookings_keyboard, confirm_cancel_keyboard
from callbacks import Day, Time, Cancel
from utils import today, is_bookable
from settings import settings


router = Router()


async def notify_admin(callback, text: str):
    try:
        await callback.bot.send_message(settings.admin_id, text)
    except TelegramForbiddenError:
        pass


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
        return await calclback.message.edit_text(texts.ERR_BAD_DATA)
    if not is_bookable(starts_at):
        return await callback.message.edit_text(texts.ERR_UNAVAILABLE)
    if not await add_booking(session, callback.from_user, starts_at):
        return await callback.message.edit_text(texts.ERR_UNAVAILABLE)
    await callback.message.edit_text(texts.booked(starts_at))
    await notify_admin(callback, texts.admin_new_booking(callback.from_user.full_name, callback.from_user.id, starts_at))


@router.callback_query(F.data == 'my')
async def show_my_bookings(callback: CallbackQuery, session: AsyncSession):
    bookings = await get_bookings_by_client_id(session, callback.from_user.id)
    if not bookings:
        return await callback.message.edit_text(texts.MY_EMPTY)
    await callback.message.edit_text(
        texts.MY_LIST,
        reply_markup=my_bookings_keyboard(bookings)
    )


@router.callback_query(Cancel.filter())
async def cancel_booking(callback: CallbackQuery, callback_data: Cancel, session: AsyncSession):
    if not callback_data.confirmed:
        return await callback.message.edit_text(
            texts.CANCEL_ASK,
            reply_markup=confirm_cancel_keyboard(callback_data.booking_id)
        )

    booking = await delete_booking(session, callback_data.booking_id, callback.from_user.id)
    if not booking:
        return await callback.message.edit_text(texts.ERR_BAD_DATA)

    await callback.message.edit_text(texts.canceled(booking.starts_at))
    await notify_admin(callback, texts.admin_canceled(callback.from_user.full_name, callback.from_user.id, booking.starts_at))
