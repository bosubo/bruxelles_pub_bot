import asyncio
import logging
from pathlib import Path

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from dotenv import load_dotenv

from bot.config import get_settings
from bot.handlers.common import router as common_router
from bot.runtime import single_instance_lock


async def main() -> None:
    load_dotenv()
    settings = get_settings()

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

    bot = Bot(
        token=settings.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    me = await bot.get_me()
    actual_username = (me.username or "").lstrip("@")
    if actual_username.lower() != settings.bot_username.lower():
        raise RuntimeError(
            f"BOT_TOKEN belongs to @{actual_username}, "
            f"but BOT_USERNAME is @{settings.bot_username}."
        )
    logging.info("Authorized as @%s (id=%s)", actual_username, me.id)

    dp = Dispatcher()
    dp.include_router(common_router)

    try:
        await bot.delete_webhook(drop_pending_updates=True)
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    try:
        lock_file = Path(__file__).resolve().parent / ".bot.lock"
        with single_instance_lock(str(lock_file)):
            asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        print("Bot stopped")
