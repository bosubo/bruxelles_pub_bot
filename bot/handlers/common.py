from aiogram import Router
from aiogram.filters import CommandStart, Command
from aiogram.filters.command import CommandObject
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
    ReplyKeyboardRemove,
)

from bot.config import Settings, get_settings

router = Router()


def build_actions_keyboard(settings: Settings) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Связаться с рестораном",
                    url=f"https://t.me/{settings.manager_username}",
                )
            ],
            [
                InlineKeyboardButton(
                    text="Забронировать стол",
                    url=settings.booking_url,
                )
            ],
            [
                InlineKeyboardButton(
                    text="Общий бот Комитет",
                    url=settings.common_bot_url,
                )
            ],
        ]
    )


@router.message(CommandStart())
async def start_handler(message: Message, command: CommandObject) -> None:
    settings = get_settings()
    name = message.from_user.first_name if message.from_user else "друг"
    slug = (command.args or "").strip().lower()

    cleanup_message = await message.answer(
        "Обновляю интерфейс…",
        reply_markup=ReplyKeyboardRemove(),
    )
    await cleanup_message.delete()

    if slug and slug != settings.brand_slug:
        await message.answer(
            f"Привет, {name}!\n"
            "Эта ссылка относится к другому ресторану, но ты уже в нужном боте.",
        )

    keyboard = build_actions_keyboard(settings)
    await message.answer(
        f"Привет, {name}!\n"
        f"Ты в боте {settings.brand_name}, выбери нужное действие ниже.",
        reply_markup=keyboard,
    )


@router.message(Command("help"))
async def help_handler(message: Message) -> None:
    settings = get_settings()
    await message.answer(
        "Доступные команды:\n"
        "/start — запуск бота\n"
        "/help — помощь\n"
        "/about — о боте\n\n"
        f"Deeplink для этого бота: t.me/{settings.bot_username}?start={settings.brand_slug}"
    )


@router.message(Command("about"))
async def about_handler(message: Message) -> None:
    settings = get_settings()
    await message.answer(
        f"Официальный бот {settings.brand_name}.\n"
        "Здесь можно быстро связаться с рестораном и перейти к бронированию."
    )
