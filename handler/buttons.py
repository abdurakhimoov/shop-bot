from aiogram.types import (
    ReplyKeyboardMarkup, ReplyKeyboardRemove, 
    KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup,
)
from aiogram.types import FSInputFile
from database.query import get_foods
from aiogram.utils.keyboard import InlineKeyboardBuilder

##----------------- buttons -----------------##


region = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text='uzb🇺🇿', callback_data='uzb'),
            InlineKeyboardButton(text='eng🇺🇸', callback_data='eng')
        ]
    ]
)

register_ikb = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Register📑", callback_data='register')]
    ],
    resize_keyboard=True
)

menu_kb = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="📋 Menu"),
            KeyboardButton(text="🛒 Buyurtmalar")
        ],
        [
            KeyboardButton(text="📞 Aloqa"),
            KeyboardButton(text="⚙️ Sozlamalar")
        ]
    ],
    resize_keyboard=True
)

phone = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="telefon raqamni yuborish☎️",request_contact=True)]
    ],
    resize_keyboard=True
)

location = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Joylashuvni yuborish📍",request_location=True)]
    ],
    resize_keyboard=True
)

async def food_button():

    buttons = InlineKeyboardBuilder()

    for i in get_foods():
        buttons.add(InlineKeyboardButton(text=i[1], callback_data=f"food_{i[0]}"))
    return buttons.adjust(2).as_markup()

def plus_minus_button(food_id, quantity=1):
    buttons_media = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="➖", callback_data=f"minus_{food_id}_{quantity}"),
                InlineKeyboardButton(text=f"{quantity}", callback_data=f"quantity_{quantity}"),
                InlineKeyboardButton(text="➕", callback_data=f"plus_{food_id}_{quantity}")
            ],
            [
                InlineKeyboardButton(text="🔙 Ortga", callback_data="cancel_food"),
                InlineKeyboardButton(text="Oldinga 🔜", callback_data=f"next_food_{food_id}_{quantity}")
            ]
        ]
    )
    return buttons_media


##----------------- texts -----------------##


food_text = """
👋 Assalomu alaykum! Bizning FastFoodBot ga xush kelibsiz!
🍕🍔🌯 Tezkor va mazali taomlarni buyurtma qilish uchun avval ro'yxatdan o'ting.

Iltimos, quyidagi ma'lumotlaringizni kiriting:
    1️⃣ To'liq ismingiz ✍️
    2️⃣ Telefon raqamingiz 📱 (kontakt yuborishingiz ham mumkin)
    3️⃣ Yetkazib berish manzilingiz 🏠

✅ Ro'yxatdan o'tib bo'lgach, siz osonlik bilan buyurtma bera olasiz.
"""

menu_register = (
f"👋Assalomu alaykum!\n"
"✅Siz allaqachon ro'yxatdan o'tgansiz!\n\n"
"🍕 Marhamat, menyudan tanlang:"
)

success_text = (
    "🎉 Tabriklaymiz, siz muvaffaqiyatli ro'yxatdan o'tdingiz!\n\n"
    "🍕 Endi siz bizning bot orqali tezkor va mazali taomlarga buyurtma bera olasiz.\n"
    "⬇️ Quyidagi menyudan keraklisini tanlang."
)


contact = (
        "📞 Aloqa uchun:\n\n"
        "Agar savollaringiz bo'lsa yoki buyurtma bilan\n"
        "bog'liq muamo yuz bersa, biz bilan bemalol\n"
        "bog'lanishingiz mumkin\n\n"
        "📱 Telefon: +998 99 123 45 67\n"
        "👤 Admin: @admin_username\n"
        "⏰ Ish vaqti: 09:00 - 21:00 (har kuni)\n\n"
        "‼️ Iltimos, murojatingizni aniq va qisqa yozing\n"
        "-tezroq yordam bera olamiz"
)

##----------------- images url -----------------##

menu_fastfood_photo = FSInputFile("images/fastfood.jpg")
