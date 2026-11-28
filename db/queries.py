from datetime import datetime
from db.models import Client, Booking


async def add_booking(session, user, starts_at: datetime):
    await session.merge(Client(id=user.id, name=user.full_name))
    session.add(Booking(client_id=user.id, starts_at=starts_at))
    await session.commit()
