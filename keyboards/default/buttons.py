from aiogram.types import KeyboardButton, ReplyKeyboardMarkup


def phone_number_btn(lang):
    btn_text = {
        'uz': "📲 Telefon raqamni yuborish",
        'ru': "📲 Отправить номер телефона",
        'en': "📲 Send phone number"
    }

    kb = ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text=btn_text.get(lang, btn_text["uz"]),
                    request_contact=True
                )
            ]
        ],
        resize_keyboard=True
    )

    return kb

def main_menu_btn():
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text="Baho berish",
                )
            ]
        ],
        resize_keyboard=True
    )

    return kb

def admin_menu_btn():
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text="Mahsulot qo'shish",
                )
                
            ],
            [KeyboardButton(text="Kanal qo'shish"), KeyboardButton(text="Kanal o'chirish")],

        ],
        resize_keyboard=True
    )

    return kb