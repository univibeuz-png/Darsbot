from aiogram.fsm.state import State, StatesGroup


class RegistrationState(StatesGroup):
    waiting_for_lang = State()
    waiting_for_phone = State()


class ProductState(StatesGroup):
    waiting_for_img = State()
    waiting_for_description = State()
    waiting_for_price = State()

class ChannelStates(StatesGroup):
    waiting_for_channel_id = State()  # for adding
    waiting_for_channel_id_to_delete = State()
