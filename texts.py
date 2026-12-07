import html
from datetime import datetime, date

MONTHS_GEN = ["января", "февраля", "марта", "апреля", "мая", "июня",
    "июля", "августа", "сентября", "октября", "ноября", "декабря"]
MONTHS = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
    "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]
WEEKDAYS = ["пн", "вт", "ср", "чт", "пт", "сб", "вс"]



def format_date(d: date) -> str:
    return f"{d.day} {MONTHS_GEN[d.month - 1]}, {WEEKDAYS[d.weekday()]}"


def format_dt(dt: datetime) -> str:
    return f"{format_date(dt.date())} в {dt:%H:%M}"


def start(name: str) -> str:
    return (
        f"<b>👋 Привет, {html.escape(name)}!</b>\n\n"
        "Я помогу записаться за пару нажатий.\n"
        "Выберите, что нужно 👇"
    )


CHOOSE_DATE = "📅 <b>Выберите дату</b>"


def choose_time(day: date) -> str:
    return f"📅 <b>{format_date(day)}</b>\n🕒 <b>Выберите время</b>"


def booked(dt: datetime) -> str:
    return (
        "✅ <b>Вы записаны!</b>\n\n"
        f"📅 {format_date(dt)}\n"
        f"🕒 {dt:%H:%M}\n\n"
        "Ждем 💈"
    )
    

MY_EMPTY = (
    "📋 <b>Мои записи</b>\n\n"
    "Пока записей нет.\n"
    "Нажмите «Записаться», чтобы выбрать время."
)


MY_LIST = "📋 <b>Мои записи</b>\n\nНажмите на запись, чтобы отменить."


ADMIN_MENU = "🔧 <b>Админ-панель</b>\nЧто показать?"


def admin_day(day: date, bookings) -> str:
    head = f"📅 <b>{format_date(day)}</b>\n"
    if not bookings:
        return head + "\nЗаписей нет, день свободен 🎉"
    lines = '\n'.join(f"🕒 {b.starts_at:%H:%M} - {html.escape(b.client.name)}" for b in bookings)
    return f"{head}Записей: {len(bookings)}\n\n{lines}"


def admin_new_booking(name: str, user_id: int, dt: datetime) -> str:
    return (
        "🔔 <b>Новая запись!</b>\n\n"
        f"👤 <a href=\"tg://user?id={user_id}\">{html.escape(name)}</a>\n"
        f"📅 {format_date(dt.date())}\n"
        f"🕒 {dt:%H:%M}"
    )

CANCEL_ASK = "❓ <b>Отменить запись?</b>"


def canceled(dt: datetime) -> str:
    return f"🗑 <b>Запись отменена</b>\n\n📅 {format_dt(dt)}"


def admin_canceled(name: str, user_id: int, dt: datetime) -> str:
    return (
        "🚫 <b>Запись отменена</b>\n\n"
        f"👤 <a href=\"tg://user?id={user_id}\">{html.escape(name)}</a>\n"
        f"📅 {format_date(dt.date())}\n"
        f"🕒 {dt:%H:%M}"
    )


ERR_BAD_DATA = "⚠️ Что-то пошло не так. Попробуйте ещё раз."
ERR_UNAVAILABLE = "😔 Это время недоступно. Выберите другое."
