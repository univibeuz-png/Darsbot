from loader import dp,bot
from utils.notify_admins import on_startup_notify
from utils.set_bot_commands import set_default_commands
import asyncio
from handlers.users.start import router
from handlers.users.help import router as help_router
from handlers.users.feedback import router as feedback_router
from handlers.users.admin import router as admin_router
from utils.db_api.tables import create_tables
from middlewares.subscription import CheckSubscribeMiddleware

async def main():
    await set_default_commands(bot)
    await on_startup_notify(bot)
    dp.message.middleware(CheckSubscribeMiddleware(bot=bot))
    dp.callback_query.middleware(CheckSubscribeMiddleware(bot))
    dp.include_router(router)
    dp.include_router(help_router)
    dp.include_router(feedback_router)
    dp.include_router(admin_router)

    
    create_tables()
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())