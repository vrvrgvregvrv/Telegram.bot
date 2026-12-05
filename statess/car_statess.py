from aiogram.fsm.state import State, StatesGroup
class CarState(StatesGroup):
    car_tur = State()
    car_name = State()
    car_color = State()
    car_narxi = State()
    car_yili = State()
