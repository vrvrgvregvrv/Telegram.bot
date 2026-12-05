# from aiogram.utils.keyboard import ReplyKeyboardBuilder
# from aiogram.types import (
#     WebAppInfo,
#     KeyboardButtonRequestUsers,
#     KeyboardButtonRequestChat
# )
# def snov_tugma():
#     b = ReplyKeyboardBuilder()
#     b.button(
#         text="oddiy"
#     )
#     b.button(
#         text="telefon",
#         request_contact=True,
#     )
#     b.button(
#         text="joylashuv",
#         request_location=True,
#     )
#     b.button(
#         text="youtube ilovsi",
#         web_app=WebAppInfo(
#             url="https://www.youtube.com/",
#         )
#     )
#     b.button(
#         text="ism",
#         request_contact=True,
#     )
#     b.button(
#         text="users",
#         request_users=KeyboardButtonRequestUsers(
#             request_id=54,
#             user_is_bot=False,
#             user_is_premium=True,
#             max_quantity=9
#         )
#     )
#     b.button(
#         text="users",
#         request_users=KeyboardButtonRequestUsers(
#             request_id=546,
#             user_is_bot=False,
#             user_is_premium=True,
#             max_quantity=10
#         )
#     )
#     b.button(
#         text="guruh",
#         request_chat=KeyboardButtonRequestChat(
#             request_id=1,
#             chat_is_channel=False,
#             chat_is_forum=False,
#             chat_has_username=True,
#             # chat_is_created=True,
#             # bot_is_member=False,
#         )
#     )
#     b.adjust(2)
#     return b.as_markup(resize_keyboard=True)

from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.types import KeyboardButtonRequestUsers, KeyboardButtonRequestChat
def snov_tugma():
    b = ReplyKeyboardBuilder()
    b.button(
        text="users",
        request_users=KeyboardButtonRequestUsers(
            request_id=1,
            user_is_bot=False,
            max_quantity=3,
            request_name=True,
            request_username=True,
            request_photo=True,
        )
    )
    # b.adjust(3)
    # return b.as_markup(resize_keyboard=True)
    b.button(
        text="bot",
        request_users=KeyboardButtonRequestUsers(
            request_id=2,
            user_is_bot=True,
            max_quantity=5,
            request_name=True,
            request_username=True,
            request_photo=True
        )
    )
    b.button(
        text="kanal",
        request_chat=KeyboardButtonRequestChat(
            request_id=345,
            chat_is_channel=True,
            request_title=True,
            request_username=True,
            request_photo=True
        )
    )
    b.button(
        text="gurpa",
        request_chat=KeyboardButtonRequestChat(
            request_id=4,
            chat_is_channel=False,
            request_title=True,
            request_username=True,
            request_photo=True,
        )
    )
    b.adjust(3)
    return b.as_markup(resize_keyboard=True)











