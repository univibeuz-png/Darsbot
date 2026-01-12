from aiogram import types, Router, F


from keyboards.inline.inlines import star_btn

router = Router()


@router.message(F.text.in_(["Baho berish"]))
async def nimadir_funksiya(message:types.Message):
    await message.answer(
        text= "Bahoni tanlang va tasdiqlash tugmasini bosing",
        reply_markup=star_btn()
    )

@router.callback_query(F.data.startswith("feedback_star_"))
async def get_start(call: types.CallbackQuery ):
    decision = call.data.split("_")[2]

    if decision.isdigit():
        await call.message.edit_text(
            text=call.message.text,
            reply_markup=star_btn(int(decision))
        )
    
