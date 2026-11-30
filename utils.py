from datetime import date, timedelta, datetime
from zoneinfo import ZoneInfo
from settings import settings


TZ = ZoneInfo(settings.timezone)


def now() -> datetime:
    return datetime.now(TZ).replace(tzinfo=None)


def today() -> date:
    return now().date()
