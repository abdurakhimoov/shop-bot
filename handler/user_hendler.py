from aiogram.types import Message
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram import F, Router
from aiogram.fsm.state import StatesGroup, State

user_hendler = Router()

@user_hendler.message(CommandStart())
async def start(message:Message):
    await message.answer("user_panel -- ishaldi")