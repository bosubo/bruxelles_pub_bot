from aiogram import Router
from aiogram.filters import CommandStart, Command
from aiogram.filters.command import CommandObject
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
    ReplyKeyboardRemove,
)

from bot.config import get_bot_username
from bot.data.restaurants import get_restaurant, list_restaurants

router = Router()


def build_actions_keyboard(manager_username: str, booking_url: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Связаться с рестораном",
                    url=f"https://t.me/{manager_username}",
                )
            ],
            [
                InlineKeyboardButton(
                    text="Забронировать стол",
                    url=booking_url,
                )
            ],
            [
                InlineKeyboardButton(
                    text="Общий бот Комитет",
                    url="https://t.me/Komitet_rest_bot",
                )
            ],
        ]
    )


@router.message(CommandStart())
async def start_handler(message: Message, command: CommandObject) -> None:
    name = message.from_user.first_name if message.from_user else "друг"
    slug = (command.args or "").strip().lower()

    await message.answer(" ", reply_markup=ReplyKeyboardRemove())

    if slug:
        restaurant = get_restaurant(slug)
        if not restaurant:
            await message.answer(
                "Не нашел ресторан по этой ссылке. Используй /restaurants для списка ресторанов.",
            )
            return

        keyboard = build_actions_keyboard(
            manager_username=restaurant.manager_username,
            booking_url=restaurant.booking_url,
        )
        await message.answer(
            f"Привет, {name}!\n"
            "Ты в боте паба Брюссель, выбери нужное действие ниже.",
            reply_markup=keyboard,
        )
        return

    restaurant = get_restaurant("brussels")
    if restaurant:
        keyboard = build_actions_keyboard(
            manager_username=restaurant.manager_username,
            booking_url=restaurant.booking_url,
        )
        await message.answer(
            f"Привет, {name}!\n"
            "Ты в боте паба Брюссель, выбери нужное действие ниже.",
            reply_markup=keyboard,
        )
        return

    await message.answer(f"Привет, {name}!\nЯ готов к работе.")


@router.message(Command("help"))
async def help_handler(message: Message) -> None:
    bot_username = get_bot_username()
    await message.answer(
        "Доступные команды:\n"
        "/start — запуск бота\n"
        "/help — помощь\n"
        "/restaurants — список ресторанов\n\n"
        f"Также можно зайти по deeplink: t.me/{bot_username}?start=restaurant_slug"
    )


@router.message(Command("about"))
async def about_handler(message: Message) -> None:
    await message.answer(
        "Это базовый шаблон на aiogram 3.\n"
        "Его можно расширить под твою задачу: заявки, меню, оплаты, CRM и т.д."
    )


@router.message(Command("restaurants"))
async def restaurants_handler(message: Message) -> None:
    bot_username = get_bot_username()
    restaurants = list_restaurants()
    lines = ["Доступные рестораны:"]
    for item in restaurants:
        lines.append(
            f"- {item.name}: t.me/{bot_username}?start={item.slug}"
        )
    await message.answer("\n".join(lines))
