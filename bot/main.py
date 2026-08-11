import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command

from database import (
    init_db,
    add_user,
    get_user,
    set_wallet,
    create_withdraw,
    add_balance,
    get_news,
    get_bots,
    get_top
)

from keyboards import (
    main_keyboard,
    profile_keyboard,
    cancel_keyboard
)

from admin import router as admin_router


TOKEN = os.getenv("8957075803:AAHtdILTaDnczKwtxWGk7GYwDy7vx5PSqPI")

ADMIN_ID = 8965415545


bot = Bot(TOKEN)

dp = Dispatcher()


dp.include_router(admin_router)


state = {}



# ---------- START ----------

@dp.message(Command("start"))
async def start(message: Message):

    uid = message.from_user.id

    add_user(uid)

    user = get_user(uid)

    if uid == ADMIN_ID:
        add_balance(uid,0)

    await message.answer(
        "👋 Добро пожаловать в MyLru!",
        reply_markup=main_keyboard(
            user and user[4] == 1
        )
    )



# ---------- PROFILE ----------

@dp.message(lambda m: m.text == "👤 Профиль")
async def profile(message: Message):

    user = get_user(
        message.from_user.id
    )

    await message.answer(
        f"""
👤 Профиль

🆔 ID:
{user[0]}

💰 Баланс:
{user[1]}₽

💳 Реквизиты:
{user[3] or "Нет"}
""",
        reply_markup=profile_keyboard()
    )



# ---------- WALLET ----------

@dp.message(lambda m: m.text == "➕ Добавить реквизиты")
async def wallet(message: Message):

    state[message.from_user.id] = "wallet"

    await message.answer(
        "Отправь реквизит:",
        reply_markup=cancel_keyboard()
    )



@dp.message(lambda m: m.text == "❌ Отмена")
async def cancel(message: Message):

    state.pop(
        message.from_user.id,
        None
    )

    user = get_user(
        message.from_user.id
    )

    await message.answer(
        "Отменено",
        reply_markup=main_keyboard(
            user and user[4] == 1
        )
    )



@dp.message(lambda m: m.from_user.id in state)
async def states(message: Message):

    uid = message.from_user.id

    if state[uid] == "wallet":

        set_wallet(
            uid,
            "TEXT",
            message.text
        )

        del state[uid]

        await message.answer(
            "✅ Реквизиты сохранены"
        )



# ---------- WITHDRAW ----------

@dp.message(lambda m: m.text == "💸 Вывести")
async def withdraw(message: Message):

    state[message.from_user.id] = "withdraw"

    await message.answer(
        "Напиши сумму вывода:",
        reply_markup=cancel_keyboard()
    )



@dp.message(lambda m: m.text and m.from_user.id in state and state[m.from_user.id]=="withdraw")
async def withdraw_amount(message: Message):

    uid = message.from_user.id

    try:
        amount = int(message.text)

    except:
        await message.answer(
            "Введите число"
        )
        return


    user = get_user(uid)


    if user[1] < amount:

        await message.answer(
            "❌ Недостаточно средств"
        )

    else:

        create_withdraw(
            uid,
            amount
        )

        await message.answer(
            "✅ Заявка отправлена"
        )


    del state[uid]



# ---------- NEWS ----------

@dp.message(lambda m: m.text=="📰 Новости")
async def news(message: Message):

    data = get_news()

    if not data:
        await message.answer(
            "Новостей пока нет"
        )
        return

    await message.answer(
        "\n\n".join(data)
    )



# ---------- BOTS ----------

@dp.message(lambda m: m.text=="🤖 Актуальные боты")
async def bots(message: Message):

    data = get_bots()

    if not data:
        await message.answer(
            "Ботов пока нет"
        )
        return

    await message.answer(
        "\n\n".join(data)
    )



# ---------- TOP ----------

@dp.message(lambda m: m.text=="🏆 Топ")
async def top(message: Message):

    await message.answer(
        get_top()
    )



async def main():

    init_db()

    await dp.start_polling(bot)



if __name__ == "__main__":
    asyncio.run(main())
