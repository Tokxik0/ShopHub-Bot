from aiogram import Router, F
from aiogram.types import CallbackQuery

router = Router()


@router.callback_query(F.data == "product_test")
async def product_test(callback: CallbackQuery):
    print(">>> PRODUCTS TEST ROUTER")

    await callback.answer()

    await callback.message.answer(
        "Le router de test fonctionne ! 🧪"
    )
