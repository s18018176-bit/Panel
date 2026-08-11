from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command

from database import (
    add_news,
    get_news,
    add_bot,
    get_bots,
    set_top,
    get_top,
    get_withdrawals,
    update_withdraw,
    make_admin
)


router = Router()


MAIN_ADMIN = 8965415545


def is_admin(user_id):
    return user_id == MAIN_ADMIN



@router.message(Command("admin"))
async def admin_panel(message: Message):

    if not is_admin(message.from_user.id):
        return

    await message.answer(
        """
⚙️ Админ панель

📰 Новости:
/addnews текст

🤖 Боты:
/addbot текст

🏆 Топ:
/settop текст

💸 Выплаты:
/withdraws

👑 Админ:
/addadmin ID
"""
    )



@router.message(Command("addnews"))
async def add_news_cmd(message: Message):

    if not is_admin(message.from_user.id):
        return

    text = message.text.replace("/addnews","").strip()

    if not text:
        await message.answer("Напиши текст новости")
        return

    add_news(text)

    await message.answer("✅ Новость добавлена")



@router.message(Command("news"))
async def news(message: Message):

    data = get_news()

    if not data:
        await message.answer("Новостей нет")
        return

    text = "📰 Новости:\n\n"

    for n in data:
        text += f"• {n}\n"

    await message.answer(text)



@router.message(Command("addbot"))
async def add_bot_cmd(message: Message):

    if not is_admin(message.from_user.id):
        return

    text = message.text.replace("/addbot","").strip()

    if not text:
        await message.answer("Напиши информацию о боте")
        return

    add_bot(text)

    await message.answer("🤖 Бот добавлен")



@router.message(Command("bots"))
async def bots(message: Message):

    data = get_bots()

    if not data:
        await message.answer("Ботов нет")
        return

    text = "🤖 Боты:\n\n"

    for b in data:
        text += f"• {b}\n"

    await message.answer(text)



@router.message(Command("settop"))
async def set_top_cmd(message: Message):

    if not is_admin(message.from_user.id):
        return

    text = message.text.replace("/settop","").strip()

    if not text:
        await message.answer("Напиши топ")
        return

    set_top(text)

    await message.answer("🏆 Топ обновлён")



@router.message(Command("top"))
async def top(message: Message):

    await message.answer(
        "🏆 Топ:\n\n" + get_top()
    )



@router.message(Command("addadmin"))
async def add_admin_cmd(message: Message):

    if not is_admin(message.from_user.id):
        return

    args = message.text.split()

    if len(args) < 2:
        await message.answer(
            "Пример:\n/addadmin 123456789"
        )
        return

    make_admin(int(args[1]))

    await message.answer("✅ Админ добавлен")



@router.message(Command("withdraws"))
async def withdraws(message: Message):

    if not is_admin(message.from_user.id):
        return

    data = get_withdrawals()

    if not data:
        await message.answer("Заявок нет")
        return

    text = "💸 Выплаты:\n\n"

    for w in data:
        text += (
            f"ID: {w[0]}\n"
            f"Пользователь: {w[1]}\n"
            f"Сумма: {w[2]}\n"
            f"Статус: {w[3]}\n\n"
        )

    await message.answer(text)
