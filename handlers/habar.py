from aiogram import types, filters, Router, F
rt= Router()
@rt.message(F.text, F.chat.type == "private")
async def test(msg: types.Message):
    await msg.answer("siz matn yubordingiz")

@rt.message(F.sticker)
async def test(msg: types.Message):
    await msg.answer("siz sticker yubordingiz")

@rt.message(F.photo)
async def test(msg: types.Message):
    await msg.answer("siz rasm yubordingiz")

@rt.message(F.animation)
async def test(msg: types.Message):
    await msg.answer("siz gif yubordingiz")

@rt.message(F.voice)
async def test(msg: types.Message):
    await msg.answer("siz ovozli xabar yubordingiz")

@rt.message(F.document)
async def test(msg: types.Message):
    await msg.answer("siz hujjat yubordingiz")

@rt.message(F.audio)
async def test(msg: types.Message):
    await msg.answer("siz audio yubordingiz")

@rt.message(F.video)
async def test(msg: types.Message):
    await msg.answer("siz video yubordingiz")

@rt.message(F.video_note)
async def test(msg: types.Message):
    await msg.answer("siz dumaloq video yubordingiz")













