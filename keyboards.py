import calendar

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from callbacks import Day, Time
from datetime import date, time, datetime, timedelta
from settings import settings


MONTHS = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
     "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]
WEEKDAYS = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]



def main_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📅 Записаться", callback_data="book")],
        [InlineKeyboardButton(text="❌ Отменить запись", callback_data="cancel_book")]
    ])


def week_row(week: list[date], month: int, start: date, end: date) -> list:
    row = []
    for day in week:
        if day.month == month and start <= day <= end:
            row.append(InlineKeyboardButton(text=str(day.day), callback_data=Day.of(day).pack()))
            continue
        row.append(InlineKeyboardButton(text=".", callback_data="noop"))
    return row


def month_rows(year: int, month: int, start: date, end: date) -> list:
    rows = [
        [InlineKeyboardButton(text=MONTHS[month - 1], callback_data="noop")],
        [InlineKeyboardButton(text=w, callback_data="noop") for w in WEEKDAYS]
    ]
    for week in calendar.Calendar().monthdatescalendar(year, month):
        if week[-1] < start or week[0] > end:
            continue
        rows.append(week_row(week, month, start, end))
    return rows


def calendar_keyboard(start: date) -> InlineKeyboardMarkup:
    end = start + timedelta(days=settings.book_days)
    rows = []
    
    year, month = start.year, start.month
    while (year, month) <= (end.year, end.month):
        rows += month_rows(year, month, start, end)
        year, month = year + (month == 12), (month % 12) + 1

    return InlineKeyboardMarkup(inline_keyboard=rows)


def time_keyboard(day: date) -> InlineKeyboardMarkup:
    rows = []
    for i in range(settings.work_start, settings.work_end):
        dt = datetime.combine(day, time(i))
        rows.append([InlineKeyboardButton(text=f"{i}:00", callback_data=Time.of(dt).pack())])

    return InlineKeyboardMarkup(inline_keyboard=rows)
