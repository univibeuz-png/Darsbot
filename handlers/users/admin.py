from aiogram import types, Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from aiogram.types import ChatMemberAdministrator, ChatMemberOwner
from aiogram.exceptions import TelegramForbiddenError


from loader import bot
from states.states import ProductState, ChannelStates
from filters.is_admin import check_admin
from keyboards.default.buttons import admin_menu_btn
from utils.db_api.admin_queries import add_product as add_product_db
from utils.db_api.channel_queries import add_channel_to_database, delete_channel_from_database

router = Router()


@router.message(Command('admin'))
async def admin_panel(message: types.Message):
    if not check_admin(message.from_user.id):
        return
    
    await message.answer(
        text="Admin panel",
        reply_markup= admin_menu_btn()
    )


@router.message(F.text == "Mahsulot qo'shish")
async def add_product(message: types.Message, state: FSMContext):
    await message.answer(
        text="Mahsulot rasmini tashen"
    )

    await state.set_state(ProductState.waiting_for_img)

@router.message(ProductState.waiting_for_img)
async def add_product(message: types.Message, state: FSMContext):
    if not message.photo:
        await message.answer(
            text="Iltimos rasm yuboring"
        )
        return
    img_id = message.photo[-1].file_id
    await state.update_data(waiting_for_img = img_id)
    await message.answer(
        text= "Product haqida qisqacha ma'lumot bering"
    )
    await state.set_state(ProductState.waiting_for_description)


@router.message(ProductState.waiting_for_description)
async def add_product_description(message: types.Message, state: FSMContext):
    if not message.text:
        await message.answer(
            text="Iltimos, matn ko'rinishida tavsif yuboring"
        )
        return

    await state.update_data(description=message.text)
    await message.answer(
        text="Mahsulot narxini yuboring"
    )
    await state.set_state(ProductState.waiting_for_price)


@router.message(ProductState.waiting_for_price)
async def add_product_price(message: types.Message, state: FSMContext):
    try:
        price = float(message.text.replace(",", "."))
    except (AttributeError, ValueError):
        await message.answer(
            text="Narxni faqat sonlarda kiriting"
        )
        return

    data = await state.get_data()
    file_id = data.get("waiting_for_img")
    description = data.get("description", "")

    if not file_id:
        await message.answer(
            text="Mahsulot rasmini qaytadan yuboring"
        )
        await state.clear()
        return

    add_product_db(
        file_id=file_id,
        description=description,
        price=price
    )

    await message.answer(
        text="Mahsulot muvaffaqiyatli qo'shildi ✅"
    )
    await state.clear()


@router.message(F.text == "Kanal qo'shish")
async def start_add_channel(message: Message, state: FSMContext):
    user_id = message.from_user.id
    if not check_admin(user_id=user_id):
        await message.answer(
            text="Bu funksiya faqat admin uchun",
        )
        return
    await state.set_state(ChannelStates.waiting_for_channel_id)
    await message.answer("📢 Kanal ID raqamini yuboring:", reply_markup=admin_menu_btn())


@router.message(ChannelStates.waiting_for_channel_id)
async def process_channel_id(message: Message, state: FSMContext):
    try:
        channel_id = int(message.text.strip())
    except ValueError:
        await message.answer("❌ Iltimos, to'g'ri raqam yuboring.")
        return

    # try:
    #     member = await bot.get_chat_member(chat_id=channel_id, user_id=( bot.me).id)

    #     if not isinstance(member, (ChatMemberAdministrator, ChatMemberOwner)):
    #         await message.answer("❌ Bot kanalga admin sifatida qo‘shilmagan. Iltimos, avval kanalga admin qilib qo‘shing.")
    #         return

    except TelegramForbiddenError:
        await message.answer("❌ Bot bu kanalga qo‘shilmagan yoki kanal yopiq.")
        return
    except Exception as e:
        await message.answer(f"❌ Xatolik yuz berdi: {e}")
        return

    success = add_channel_to_database(channel_id)
    await state.clear()

    if success:
        await message.answer(f"✅ Kanal bazaga qo‘shildi: <code>{channel_id}</code>", parse_mode="HTML")
    else:
        await message.answer("⚠️ Bu kanal allaqachon mavjud yoki xatolik yuz berdi.")



@router.message(F.text == "Kanal o'chirish")
async def start_delete_channel(message: Message, state: FSMContext):
    user_id = message.from_user.id
    if  not check_admin(user_id=user_id):
        await message.answer(
            text="Bu funksiya faqat admin uchun",
        )
        return
    await state.set_state(ChannelStates.waiting_for_channel_id_to_delete)
    await message.answer("❌ O‘chirmoqchi bo‘lgan kanal ID raqamini yuboring:")

@router.message(ChannelStates.waiting_for_channel_id_to_delete)
async def process_delete_channel(message: Message, state: FSMContext):
    try:
        channel_id = int(message.text.strip())
    except ValueError:
        await message.answer("❌ Noto‘g‘ri ID raqam. Iltimos, faqat raqam yuboring.")
        return

    success = delete_channel_from_database(channel_id)
    await state.clear()

    if success:
        await message.answer(f"✅ Kanal muvaffaqiyatli o‘chirildi: <code>{channel_id}</code>", parse_mode="HTML")
    else:
        await message.answer("⚠️ Bunday kanal topilmadi.")


