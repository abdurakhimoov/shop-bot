from aiogram.types import (Message, CallbackQuery, ReplyKeyboardRemove)
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram import F, Router
from .buttons import region, register_ikb, menu_ikb, phone, location
from database.query import is_register
import re

user_hendler = Router()

class Register(StatesGroup):
    fullname = State()
    phone = State()
    location = State()

def check_phone(phone: str) -> bool:
    pattern = r"^\+998\d{9}$"
    return bool(re.match(pattern, phone))

def check_location(lat: float, lon: float) -> bool:
    return 37 <= lat <= 45 and 55 <= lon <= 73

@user_hendler.message(CommandStart())
async def start(message: Message):
    await message.answer("Iltimos, tilni tanlang", reply_markup=region)

@user_hendler.callback_query(F.data == "uzb")
async def uzb_language(callback: CallbackQuery):
    await callback.message.edit_reply_markup(reply_markup=None)
    user_id = callback.from_user.id
    if is_register(user_id):
        menu_text = "✅ Siz allaqachon ro'yxatdan o'tgansiz!\n\n" \
                   "🍕 Marhamat, menyudan tanlang:"
        await callback.message.answer(menu_text, reply_markup=menu_ikb)
    else:
        food_text = """
        👋 Assalomu alaykum! Bizning FastFoodBot ga xush kelibsiz!
        🍕🍔🌯 Tezkor va mazali taomlarni buyurtma qilish uchun avval ro'yxatdan o'ting.

        Iltimos, quyidagi ma'lumotlaringizni kiriting:
        1️⃣ To'liq ismingiz ✍️
        2️⃣ Telefon raqamingiz 📱 (kontakt yuborishingiz ham mumkin)
        3️⃣ Yetkazib berish manzilingiz 🏠

        ✅ Ro'yxatdan o'tib bo'lgach, siz osonlik bilan buyurtma bera olasiz.
        """
        await callback.message.answer(food_text, reply_markup=register_ikb)
    await callback.answer()


@user_hendler.callback_query(F.data == "register")
async def register_hendler(callback:CallbackQuery, state:FSMContext):
    await state.set_state(Register.fullname)
    await callback.message.edit_reply_markup(reply_markup=None)
    await callback.message.answer("F.I.SH kiriting👤 " ,reply_markup=ReplyKeyboardRemove())
    await callback.answer()

@user_hendler.message(Register.fullname)
async def get_name(message:Message, state:FSMContext):
    await state.set_state(Register.phone)
    await state.update_data(fullname = message.text)
    await message.answer(f"salom {message.text} iltimos telefon raqamningizni kiriting ", reply_markup=phone)

@user_hendler.message(Register.phone)
async def get_phone(message: Message, state: FSMContext):
    user_phone = None
    if message.contact:
        user_phone = message.contact.phone_number
    elif message.text:
        user_phone = message.text.strip().replace(" ", "").replace("-", "")
    if user_phone and check_phone(user_phone):
        await state.update_data(phone=user_phone)
        await state.set_state(Register.location)
        await message.answer("Telefon raqamingiz qabul qilindi ✅")
        await message.answer("Joylashuvingizni yuboring📍", reply_markup=location)
    else:
        await message.answer("Telefon raqam Xato ⚠️", reply_markup=phone)

    

@user_hendler.message(Register.location)
async def get_location(message:Message, state:FSMContext):
    if message.location:
        lat = message.location.latitude
        lot = message.location.longitude
        await message.answer(f"{lat}.{lot}", reply_markup=ReplyKeyboardRemove())
        await state.update_data(lat=lat, lot=lot)


@user_hendler.callback_query(F.data == "eng")
async def eng_language(callback: CallbackQuery):
    await callback.message.answer("🇺🇸 Eng language") 