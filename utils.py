from datetime import date, timedelta, datetime
from zoneinfo import ZoneInfo
from settings import settings


TZ = ZoneInfo(settings.timezone)


def now() -> datetime:
    return datetime.now(TZ).replace(tzinfo=None)


def today() -> date:
    return now().date()


def is_bookable(dt: datetime) -> bool:
    last_day = today() + timedelta(days=settings.book_days)
    return (
        dt > now()
        and dt.date() <= last_day
        and settings.work_start <= dt.hour < settings.work_end
    )
