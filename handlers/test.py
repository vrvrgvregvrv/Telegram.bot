from aiogram import types, filters, Router
from aiogram.fsm.context import FSMContext
from keyboards.car_reply import (
    car_tur, car_qimmat_name, car_arzon_name, car_color, car_yili, car_narxi,
    tur, qimmat_name, arzon_name, color, narxi, yili
)
from statess.car_statess import CarState
rt = Router()
@rt.message(filters.Command("car"))
async def car_command(msg: types.Message, state: FSMContext):
    await msg.answer("mashina turini tanlang", reply_markup=car_tur())
    await state.set_state(CarState.car_tur)
@rt.message(CarState.car_tur)
async def tur_hand(msg: types.Message, state: FSMContext):
    if msg.text in tur:
        if msg.text == "🥶qimmat":
            await msg.answer("qimmat mashina nomini tanlang!", reply_markup=car_qimmat_name())
        else:
            await msg.answer("arzon mashinalardan birini tanlang!", reply_markup=car_arzon_name())
        await state.set_state(CarState.car_name)
        await state.update_data(tur2=msg.text)
    else:
        await msg.answer("bizda mavjud bo'lmagan tur tanlandi")
        await state.set_state(CarState.car_tur)
@rt.message(CarState.car_name)
async def name_hand(msg: types.Message, state: FSMContext):
    if msg.text in car_color():
        await msg.answer("rang tanlang", reply_markup=car_color())
        await state.set_state(CarState.car_color)
        await state.update_data(name2=msg.text)
    else:
        await msg.answer("bizda mavjud bo'lmagan rang tanlandi")
        await state.set_state(CarState.car_color)
@rt.message(CarState.car_narxi)
async def name_hand(msg: types.Message, state: FSMContext):
    if msg.text in car_narxi():
        await msg.answer("narxni tanlang", reply_markup=car_narxi())
        await state.set_state(CarState.car_narxi)
        await state.update_data(name2=msg.text)
    else:
        await msg.answer("bizda mavjud bo'lmagan narx tanlandi")
        await state.set_state(CarState.car_narxi)
@rt.message(CarState.car_yili)
async def name_hand(msg: types.Message, state: FSMContext):
    if msg.text in car_yili():
        await msg.answer("yilini tanlang", reply_markup=car_yili())
        await state.set_state(CarState.car_yili)
        await state.update_data(name2=msg.text)
    else:
        await msg.answer("bizda mavjud bo'lmagan yil tanlandi")
        await state.set_state(CarState.car_yili)
@rt.message(CarState.car_color)
async def color_hand(msg: types.Message, state: FSMContext):
    await msg.answer("barchasi qabul qilindi!", reply_markup=types.ReplyKeyboardRemove())
    await state.update_data(color2=msg.text)
    data = await state.get_data()
    await state.clear()
    await msg.answer(str(data))
