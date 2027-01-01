from aiogram import Router, F
from aiogram.types import CallbackQuery

router = Router()


@router.callback_query(F.data == "product_add")
async def product_add(callback: CallbackQuery):
    print(">>> PRODUCTS ROUTER")

    await callback.answer()

    await callback.message.answer(
        "Le router products fonctionne ! 🎉"
    )
