from aiogram.types import (
    ReplyKeyboardMarkup, ReplyKeyboardRemove, 
    KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup,
)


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

menu_ikb = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Menu", callback_data='menu')]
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

