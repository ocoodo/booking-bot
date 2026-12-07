from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import BigInteger, ForeignKey
from db.base import Base


class Client(Base):
    __tablename__ = 'clients'
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=False)
    name: Mapped[str]
    bookings: Mapped[list['Booking']] = relationship(back_populates='client')


class Booking(Base):
    __tablename__ = 'bookings'
    id: Mapped[int] = mapped_column(primary_key=True)
    client_id: Mapped[int] = mapped_column(ForeignKey('clients.id'))
    starts_at: Mapped[datetime] = mapped_column(unique=True)
    client: Mapped[Client] = relationship(back_populates='bookings')
