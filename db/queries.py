from sqlalchemy.orm import joinedload
from sqlalchemy import select
from datetime import datetime, date, time, timedelta
from db.models import Client, Booking
from utils import now


async def add_booking(session, user, starts_at: datetime):
    await session.merge(Client(id=user.id, name=user.full_name))
    session.add(Booking(client_id=user.id, starts_at=starts_at))
    await session.commit()


async def get_bookings_by_day(session, day: date) -> list[Booking]:
    start = datetime.combine(day, time.min)
    end = start + timedelta(days=1)
    response = await session.execute(
        select(Booking)
        .options(joinedload(Booking.client))
        .where(Booking.starts_at >= start, Booking.starts_at < end)
        .order_by(Booking.starts_at)
    )
    return list(response.scalars().all())


async def get_bookings_by_client_id(session, client_id: int) -> list[Booking]:
    response = await session.execute(
        select(Booking)
        .options(joinedload(Booking.client))
        .where(Booking.client_id == client_id, Booking.starts_at > now())
        .order_by(Booking.starts_at)
    )
    return list(response.scalars().all())
