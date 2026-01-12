from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup



def language_btn():
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🇺🇿O'zbek",
                    callback_data="language_uz"
                ),
                InlineKeyboardButton(
                    text="🇷🇺Русский",
                    callback_data="language_ru"
                ),
                InlineKeyboardButton(
                    text="🇺🇸English",
                    callback_data="language_en"
                )
            ]
        ]
    )

    return kb

def star_btn(stars = 0):
    inlines =[]

    for i in range(stars):
        kb = InlineKeyboardButton(
            text="⭐️",
            callback_data=f"feedback_star_{i+1}"
        )
        inlines.append(kb)
    
    for i in range(5-stars):
        kb = InlineKeyboardButton(
            text="☆",
            callback_data=f"feedback_star_{stars + i+1}"
        )
        inlines.append(kb)

    markup = InlineKeyboardMarkup(
        inline_keyboard=[
            inlines,
            [InlineKeyboardButton(
                text="Tasdiqlash",
                callback_data='feedback_star_confirm'
            )]
        ]
    )

    return markup