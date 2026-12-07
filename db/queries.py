from sqlalchemy.orm import joinedload
from sqlalchemy.exc import IntegrityError
from sqlalchemy import select
from datetime import datetime, date, time, timedelta
from db.models import Client, Booking
from utils import now


async def add_booking(session, user, starts_at: datetime) -> bool:
    await session.merge(Client(id=user.id, name=user.full_name))
    session.add(Booking(client_id=user.id, starts_at=starts_at))
    try:
        await session.commit()
    except IntegrityError:
        await session.rollback()
        return False
    return True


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


async def get_taken_times(session, day: date) -> set:
    bookings = await get_bookings_by_day(session, day)
    return set(b.starts_at for b in bookings)


async def delete_booking(session, booking_id: int, client_id: int) -> Booking | None:
    booking = await session.get(Booking, booking_id)
    if not booking or booking.client_id != client_id:
        return None
    await session.delete(booking)
    await session.commit()
    return booking
