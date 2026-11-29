import asyncio
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from middlewares import DbSessionMiddleware
from handlers import start, book, admin
from settings import settings


async def main():
    bot = Bot(
        token=settings.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    dp = Dispatcher()

    dp.update.middleware(DbSessionMiddleware())
    dp.include_routers(
        start.router,
        book.router,
        admin.router
    )

    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
