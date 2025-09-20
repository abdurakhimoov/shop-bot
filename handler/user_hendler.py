from aiogram.types import (Message, CallbackQuery, ReplyKeyboardRemove, FSInputFile, InputMediaPhoto)
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram import F, Router
from .buttons import (
    region, register_ikb, menu_kb, 
    phone, location, food_text, 
    menu_register, success_text, contact,
    menu_fastfood_photo, food_button, plus_minus_button)
from database.query import is_register, save_users, get_food
from .filters import check_phone, check_location

user_hendler = Router()

class Register(StatesGroup):
    fullname = State()
    phone = State()
    location = State()

@user_hendler.message(CommandStart())
async def start(message: Message):
    await message.answer("Iltimos, tilni tanlang", reply_markup=region)

@user_hendler.callback_query(F.data == "uzb")
async def uzb_language(callback: CallbackQuery):
    await callback.message.edit_reply_markup(reply_markup=None)
    user_id = callback.from_user.id
    if is_register(user_id):
        await callback.message.bot.send_message(chat_id=user_id, text=menu_register, reply_markup=menu_kb)
    else:
        await callback.message.bot.send_message(chat_id=user_id, text=food_text, reply_markup=register_ikb)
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
        if check_location(message.location.latitude, message.location.longitude):
            data = await state.get_data()
            save_users(
                data["fullname"],
                data["phone"],
                message.from_user.id,
                message.location.longitude,
                message.location.latitude,
                message.from_user.username or "NoUsername"
            )
            lat = message.location.latitude
            long = message.location.longitude
            await message.answer(f"joylashuv qabul qilindi ✅", reply_markup=ReplyKeyboardRemove())
            await message.answer(text=success_text, reply_markup=menu_kb)
            await state.update_data(lat=lat, long=long)
            await state.clear()
    else:
        await message.answer("Joylashuv hato Button orqali yuborng! ⚠️",reply_markup=location)

@user_hendler.message(F.text == "📞 Aloqa")
async def get_phone(message:Message):
    await message.answer(text=contact)

@user_hendler.message(F.text == "📋 Menu")
async def category_menu(message:Message):
    photo = menu_fastfood_photo
    await message.answer_photo(photo= photo, caption="🍴 Menyudan tanlab savatga qushing!", reply_markup= await food_button())


@user_hendler.callback_query(F.data.startswith("food_"))
async def get_one_food(call: CallbackQuery):
    try:
        id = int(call.data.split("_")[1])
        food = get_food(id)
        
        if not food:
            await call.answer("Mahsulot topilmadi! 🛑")
            return
        
        image_path = food[2]
        
        import os
        if not os.path.exists(image_path):
            print(f"❌ Rasm topilmadi: {image_path}")
            image_path = "images/default_food.jpg"
            if not os.path.exists(image_path):
                await call.answer("Rasm topilmadi! 🛑")
                return
        
        file_size = os.path.getsize(image_path) / 1024 / 1024  # MB
        if file_size > 5:
            print(f"⚠️ Rasm hajmi juda katta: {file_size:.2f}MB")
            image_path = "images/small_default.jpg"
        
        image = FSInputFile(image_path)
        media = InputMediaPhoto(
            media=image,
            caption=f"🍕 {food[1]}\n💵 Narxi: {food[3]} so'm"
        )
        
        await call.message.edit_media(
            media=media, 
            reply_markup=plus_minus_button(food[0], 1)
        )
        
    except Exception as e:
        print(f"❌ Xatolik get_one_food: {e}")
        await call.answer("Xatolik yuz berdi! 🛑")

@user_hendler.callback_query(F.data.startswith("minus_"))
async def food_minus(call: CallbackQuery):
    data = call.data.split("_")
    food_id = int(data[1])
    quantity = int(data[2])
    cheklov = 1
    if quantity > cheklov:
        quantity -= 1
        await call.message.edit_reply_markup(reply_markup=plus_minus_button(food_id, quantity))
    else:
        await call.answer(f"mahsulot {cheklov} tadan kam bo'lishi mumkin emas! 🛑")

@user_hendler.callback_query(F.data.startswith("plus_"))
async def food_plus(call: CallbackQuery):
    data = call.data.split("_")
    food_id = int(data[1])
    quantity = int(data[2])
    cheklov = 15
    if quantity < cheklov:
        quantity += 1
        await call.message.edit_reply_markup(reply_markup=plus_minus_button(food_id, quantity))
    else:
        await call.answer(f"mahsulot {cheklov} tadan ko'p bo'lishi mumkin emas! 🛑")


@user_hendler.callback_query(F.data == "cancel_food")
async def food_cancell(call:CallbackQuery):
    photo = menu_fastfood_photo
    await call.message.edit_media(media=InputMediaPhoto(media = photo, caption="🍴 Menyudan tanlab savatga qushing!"), reply_markup= await food_button())


@user_hendler.callback_query(F.data == "eng")
async def eng_language(callback: CallbackQuery):
    await callback.message.edit_reply_markup(reply_markup=None)
    await callback.message.answer("Sorry, We dont support English yet, please choose another language 🛑 (>_<)", reply_markup=region)