import asyncio

from aiogram import Bot, Dispatcher, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import CallbackQuery

from config import BOT_TOKEN

from handlers.admin import router as admin_router
from handlers.products import router as products_router
from handlers.products_test import router as products_test_router

bot = Bot(
    BOT_TOKEN,
    default=DefaultBotProperties(
        parse_mode=ParseMode.HTML
    ),
)

dp = Dispatcher()


@dp.callback_query()
async def debug(callback: CallbackQuery):
    print(">>> DP :", callback.data)


dp.include_router(admin_router)
dp.include_router(products_router)
dp.include_router(products_test_router)


async def main():
    print("Bot démarré")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
