from aiogram.types import KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder


def main_keyboard(is_admin=False):

    kb = ReplyKeyboardBuilder()

    kb.add(
        KeyboardButton(text="👤 Профиль"),
        KeyboardButton(text="💸 Вывести"),
        KeyboardButton(text="📰 Новости"),
        KeyboardButton(text="🤖 Актуальные боты"),
        KeyboardButton(text="🏆 Топ")
    )

    if is_admin:
        kb.add(
            KeyboardButton(text="⚙️ Админ")
        )

    kb.adjust(2)

    return kb.as_markup(
        resize_keyboard=True
    )



def profile_keyboard():

    kb = ReplyKeyboardBuilder()

    kb.add(
        KeyboardButton(text="➕ Добавить реквизиты"),
        KeyboardButton(text="💸 Вывести"),
        KeyboardButton(text="⬅️ Назад")
    )

    kb.adjust(2)

    return kb.as_markup(
        resize_keyboard=True
    )



def cancel_keyboard():

    kb = ReplyKeyboardBuilder()

    kb.add(
        KeyboardButton(text="❌ Отмена")
    )

    return kb.as_markup(
        resize_keyboard=True
    )
