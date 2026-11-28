from aiogram import BaseMiddleware
from db.base import Session


class DbSessionMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):
        async with Session() as session:
            data['session'] = session
            return await handler(event, data)
