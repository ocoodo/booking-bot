from datetime import date, datetime
from aiogram.filters.callback_data import CallbackData


class Day(CallbackData, prefix='day', sep='|'):
    iso: str

    @classmethod
    def of(cls, d: date) -> 'Day':
        return cls(iso=d.isoformat())

    @property
    def value(self) -> date:
        return date.fromisoformat(self.iso)


class Time(CallbackData, prefix='time', sep='|'):
    iso: str

    @classmethod
    def of(cls, dt: datetime) -> 'Time':
        return cls(iso=dt.isoformat(timespec='minutes'))

    @property
    def value(self) -> datetime:
        return datetime.fromisoformat(self.iso)


class AdminDay(Day, prefix='adm_day', sep='|'):
    pass


class Cancel(CallbackData, prefix='cancel', sep='|'):
    booking_id: int
    confirmed: bool = False
