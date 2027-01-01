from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery

from keyboards.admin import admin_menu
from keyboards.product import product_menu

router = Router()


@router.message(Command("admin"))
async def admin(message: Message):
    print(">>> /admin")
    await message.answer(
        "Menu admin",
        reply_markup=admin_menu,
    )


@router.callback_query(F.data == "admin_products")
async def admin_products(callback: CallbackQuery):
    print(">>> ADMIN_PRODUCTS")
    await callback.answer()

    await callback.message.answer(
        "Menu produits",
        reply_markup=product_menu,
    )
