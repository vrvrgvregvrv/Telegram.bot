from aiogram import filters, types, Router, F
rt = Router()
@rt.message(F.chat.type.in_(("supergroup", "group")))
async def reklama_hand(msg: types.Message):
    if msg.entities or msg.caption_entities:
        if msg.entities:
            for reklama in msg.entities:
                if reklama.type in ["mention", "url"]:
                    await msg.delete()
                    if msg.from_user.username:
                        await msg.answer(f"@{msg.from_user.username} reklama tarqatma")
                    else:
                        await msg.answer(f"{msg.from_user.first_name} reklama tarqatma!")
        else:
            if msg.caption_entities:
                for reklama in msg.caption_entities:
                    if reklama.type in ["mention", "url"]:
                        await msg.delete()
                        if msg.from_user.username:
                            await msg.answer(f"@{msg.from_user.username} reklama tarqatma")
                        else:
                            await msg.answer(f"{msg.from_user.first_name} reklama tarqatma!")