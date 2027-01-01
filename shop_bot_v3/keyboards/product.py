from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

product_menu = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="➕ Ajouter un produit",
                callback_data="product_add",
            )
        ]
    ]
)
