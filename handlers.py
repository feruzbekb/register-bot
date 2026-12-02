from telegram import (
    Update,
    ReplyKeyboardMarkup,
    KeyboardButton,
)
from telegram.ext import CallbackContext


def start(update: Update, context: CallbackContext) -> None:
    update.message.reply_text(
        "Salom botga hush kelibsiz! \n\nbotdan foydalanish uchun ro'yxatdan o'tish tugmasini bosing.",
        reply_markup=ReplyKeyboardMarkup(
            [[KeyboardButton("Ro'yxatdan o'tish")]], resize_keyboard=True
        ),
    )
