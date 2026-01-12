from aiogram import types, Router, F
from aiogram.filters import Command
from aiogram.types import ContentType
from aiogram.fsm.context import FSMContext

from states.states import RegistrationState
from keyboards.default.buttons import phone_number_btn, main_menu_btn
from keyboards.inline.inlines import language_btn
from utils.db_api.user_queries import add_user, check_user_indatabase

router = Router()

@router.message(Command(commands=["start"]))
async def bot_start(message: types.Message, state: FSMContext):
    if not check_user_indatabase(int(message.from_user.id)):
        await message.answer(
            text="<b>Bosh menu</b>",
            reply_markup=main_menu_btn()
        )
        return
    await message.answer(f"<b>Tilni tanlang:</b>", reply_markup=language_btn())
    await state.set_state(RegistrationState.waiting_for_lang)



@router.callback_query(RegistrationState.waiting_for_lang)
async def get_language(call: types.CallbackQuery,state: FSMContext):
    await call.message.edit_text(call.message.text)
    lang = (call.data.split("_"))[1]
    await state.update_data(language = lang)

    msg = {
        'uz': "Telefon raqamingizni yuboring",
        'ru': "Отправьте ваш номер телефона",
        'en': "Please send your phone number"
    }
    print(lang)
    await call.message.answer(
        text = msg.get(lang, msg['uz']),
        reply_markup=phone_number_btn(lang)
    )

    await state.set_state(RegistrationState.waiting_for_phone)




@router.message(RegistrationState.waiting_for_phone,F.content_type == ContentType.CONTACT)
async def get_contact(message: types.Message,state: FSMContext):
    result = await state.get_data()
    lang = result['language']
    phone_number = message.contact.phone_number
    fullname = message.from_user.full_name
    user_id = message.from_user.id
    username = message.from_user.username
    
    add_user(
        fullname=fullname,
        username=username,
        user_id=user_id,
        phone_number=phone_number,
        lang=lang
    )

    await message.answer(
        text="Ro'yxatdan o'tish muvaffaqiyatli✅"
    )
    await message.answer(
        text="<b>Bosh menu</b>",
        reply_markup=main_menu_btn()
    )
    await state.clear()

@router.callback_query(lambda call: call.data == "check_subscribe")
async def check_channel_subscribe(callback: types.CallbackQuery):
    # lang = get_user_language(callback.from_user.id)

    msg = {
        'uz': "✅ Siz muvaffaqiyatli tasdiqlandingiz! Endi botdan bemalol foydalanishingiz mumkin. 🎉",
        'ru': "✅ Вы успешно прошли проверку! Теперь вы можете свободно использовать бота. 🎉",
        'en': "✅ You have successfully verified! Now you can use the bot freely. 🎉"
    }

    await callback.message.edit_text(
        text= msg.get('uz', msg["uz"])
    )