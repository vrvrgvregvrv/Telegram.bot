# from aiogram import types, filters,Router
# from keyboards.SinovTugma import snov_tugma
# rt = Router()
# @rt.message(filters.Command('start'))
# async def mashiq(msg: types.Message):
#     await msg.answer("xohlagan tugmani tanla!", reply_markup=snov_tugma())
#
#
# @rt.message()
# async def tugma(msg: types.Message):
#     print(msg.user_shared)
#     print(msg.chat.shared)
#

from aiogram import types, filters, Router
from keyboards.SinovTugma import snov_tugma

rt = Router()


@rt.message(filters.Command("tugma"))
async def tugma_hand(msg: types.Message):
    await msg.answer("tanlang", reply_markup=snov_tugma())


@rt.message(filters.Command("tugma"))
async def user_hand(msg: types.Message):
    if msg.users_shared:
        for user in msg.users_shared.users:
            id = user.user_id
            ism = user.first_name or "mavjud emas"
            familya = user.last_name or "mavjud emas"
            username = f"@{user.username}" if user.username else "mavjud emas"
            rasm = user.photo[-1].file_id
            n = f"ism: {ism}\n"
            n += f"familya: {familya}\n"
            n += f"username: {username}\n"
            n += f"id: {id}\n"
            await msg.answer_photo(rasm, caption=n)

    if user.photo:
        rasm = user.photo[-1].file_id
        await msg.answer_photo(photo=rasm, caption=n)
    else:
        await msg.answer(n = "\nRasm mavjud emas")

@rt.message(filters.Command("tugma"))
async def user_hand(msg: types.Message):
    if msg.users_shared:
        for user in msg.users_shared.users:
            id = user.user_id
            ism = user.first_name or "mavjud emas"
            username = f"@{user.username}" if user.username else "mavjud emas"
            rasm = user.photo[-1].file_id
            n = f"ism: {ism}\n"
            n += f"username: {username}\n"
            n += f"id: {id}\n"
            await msg.answer_photo(rasm, caption=n)



    elif msg.chat_shared:
       chat = msg.chat_shared
    id = chat.chat_id
    title = chat.title
    username = chat.username
    rasm = chat.photo[-1].file_id
    n = f"nomi: {title}\n"
    n += f"Username: @{username}\n"
    n += f"ID: {id}\n"
    await msg.answer_photo(photo=rasm, caption=n)
    if chat.photo:
        rasm = chat.photo[-1].file_id
        await msg.answer_photo(photo=rasm, caption=n)
    else:
        await msg.answer(n + "\nRasm mavjud emas")















