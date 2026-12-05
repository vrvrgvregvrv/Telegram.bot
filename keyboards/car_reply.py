from aiogram.utils.keyboard import ReplyKeyboardBuilder
tur = ["🥶qimmat", "arzon"]
qimmat_name = ["bmw", "l9", "supra", "mers"]
arzon_name = ["jiguli", "damas", "cobalt", "matiz", "spark"]
color = ["qizil", "qora", "kok", "oq"]
narxi = ["10000$","15000","20000","5000","7000","9000","13000"]
yili = ["2015","2017","2019","2021","2023","2025"]

def car_tur():
    b = ReplyKeyboardBuilder()
    for i in tur:
        b.button(
            text=i,
        )
    b.adjust(3)
    return b.as_markup(resize_keyboard=True)
def car_qimmat_name():
    b = ReplyKeyboardBuilder()
    for i in qimmat_name:
        b.button(
            text=i,
        )
    b.adjust(3)
    return b.as_markup(resize_keyboard=True)
def car_arzon_name():
    b = ReplyKeyboardBuilder()
    for i in arzon_name:
        b.button(
            text=i,
        )
    b.adjust(3)
    return b.as_markup(resize_keyboard=True)
def car_color():
    b = ReplyKeyboardBuilder()
    for i in color:
        b.button(
            text=i,
        )
    b.adjust(3)
    return b.as_markup(resize_keyboard=True)
def car_narxi():
    b = ReplyKeyboardBuilder()
    for i in narxi:
        b.button(
            text=i
        )
    b.adjust(3)
    return b.as_markup(resize_keyboard=True)
def car_yili():
    b = ReplyKeyboardBuilder()
    for i in yili:
        b.button(
            text=i
        )