from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

admin_menu = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="📦 Produits",
                callback_data="admin_products",
            )
        ],
        [
            InlineKeyboardButton(
                text="🧪 Test Router",
                callback_data="product_test",
            )
        ],
    ]
)
