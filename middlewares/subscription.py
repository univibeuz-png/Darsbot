from aiogram import BaseMiddleware, types, Bot
from aiogram.dispatcher.middlewares.error import CancelHandler
from aiogram.types import Message, CallbackQuery
from typing import Callable, Dict, Any, Awaitable, Union

from utils.db_api.channel_queries import get_channels_from_database


class CheckSubscribeMiddleware(BaseMiddleware):
    def __init__(self, bot: Bot):
        self.bot = bot
        super().__init__()

    async def __call__(
        self,
        handler: Callable[[Union[Message, CallbackQuery], Dict[str, Any]], Awaitable[Any]],
        event: Union[Message, CallbackQuery],
        data: Dict[str, Any]
    ) -> Any:
        user = event.from_user
        user_id = user.id

        not_subscribed_channels = []
        for channel_row in get_channels_from_database():
            channel_id = int(channel_row)
            member = await self.bot.get_chat_member(chat_id=channel_id, user_id=user_id)
            if member.status == 'left':
                not_subscribed_channels.append(channel_id)

        if not_subscribed_channels:
            keyboard = []
            for ch_id in not_subscribed_channels:
                chat = await self.bot.get_chat(ch_id)
                invite_link = chat.invite_link or (await self.bot.create_chat_invite_link(chat.id)).invite_link
                keyboard.append([
                    types.InlineKeyboardButton(text=chat.full_name, url=invite_link)
                ])

            keyboard.append([
                types.InlineKeyboardButton(text="Tasdiqlash ✅", callback_data="check_subscribe")
            ])

            markup = types.InlineKeyboardMarkup(inline_keyboard=keyboard)
            text = "Botdan foydalanish uchun pastdagi <b>KANALLARGA</b> obuna bo'ling!"
            await event.answer(text, reply_markup=markup)
            raise CancelHandler()

        return await handler(event, data)
