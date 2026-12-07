import texts
import calendar
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from callbacks import Day, Time, Cancel
from datetime import date, time, datetime, timedelta
from settings import settings
from utils import is_bookable


def main_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📅 Записаться", callback_data="book")],
        [InlineKeyboardButton(text="📋 Мои записи", callback_data="my")]
    ])


def week_row(week: list[date], month: int, start: date, end: date, callback: type[Day]) -> list:
    row = []
    for day in week:
        if day.month == month and start <= day <= end:
            row.append(InlineKeyboardButton(text=str(day.day), callback_data=callback.of(day).pack()))
            continue
        row.append(InlineKeyboardButton(text=".", callback_data='noop'))
    return row


def month_rows(year: int, month: int, start: date, end: date, callback: type[Day]) -> list:
    rows = [
        [InlineKeyboardButton(text=texts.MONTHS[month - 1], callback_data='noop')],
        [InlineKeyboardButton(text=w, callback_data='noop') for w in texts.WEEKDAYS]
    ]
    for week in calendar.Calendar().monthdatescalendar(year, month):
        if week[-1] < start or week[0] > end:
            continue
        rows.append(week_row(week, month, start, end, callback))
    return rows


def calendar_keyboard(start: date, callback: type[Day] = Day) -> InlineKeyboardMarkup:
    end = start + timedelta(days=settings.book_days)
    rows = []
    
    year, month = start.year, start.month
    while (year, month) <= (end.year, end.month):
        rows += month_rows(year, month, start, end, callback)
        year, month = year + (month == 12), (month % 12) + 1

    return InlineKeyboardMarkup(inline_keyboard=rows)


def time_keyboard(day: date, taken: set[datetime]) -> InlineKeyboardMarkup:
    rows = []
    for i in range(settings.work_start, settings.work_end):
        dt = datetime.combine(day, time(i))
        if not is_bookable(dt) or dt in taken:
            continue
        rows.append([InlineKeyboardButton(text=f"{i}:00", callback_data=Time.of(dt).pack())])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def admin_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📅 Сегодня", callback_data='admin:today')],
        [InlineKeyboardButton(text="🗓 Выбрать дату", callback_data='admin:pick')]
    ])


def my_bookings_keyboard(bookings) -> InlineKeyboardMarkup:
    rows = []
    for b in bookings:  
        rows.append(
            [InlineKeyboardButton(text=f"❌ {texts.format_dt(b.starts_at)}", callback_data=Cancel(booking_id=b.id).pack())]
        )
    return InlineKeyboardMarkup(inline_keyboard=rows)


def confirm_cancel_keyboard(booking_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Да, отменить", callback_data=Cancel(booking_id=booking_id, confirmed=True).pack())],
        [InlineKeyboardButton(text="Нет", callback_data='my')]
    ])
