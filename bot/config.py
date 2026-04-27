from dataclasses import dataclass
from functools import lru_cache
import os


@dataclass(frozen=True)
class Settings:
    bot_token: str
    bot_username: str
    brand_slug: str
    brand_name: str
    manager_username: str
    booking_url: str
    common_bot_url: str


def _required_env(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(f"{name} is not set. Fill it in .env")
    return value


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    token = _required_env("BOT_TOKEN")
    bot_username = _required_env("BOT_USERNAME").lstrip("@")
    brand_slug = os.getenv("BRAND_SLUG", "brussels").strip().lower()
    if not brand_slug:
        brand_slug = "brussels"
    return Settings(
        bot_token=token,
        bot_username=bot_username,
        brand_slug=brand_slug,
        brand_name=_required_env("BRAND_NAME"),
        manager_username=_required_env("MANAGER_USERNAME").lstrip("@"),
        booking_url=_required_env("BOOKING_URL"),
        common_bot_url=os.getenv(
            "COMMON_BOT_URL",
            "https://t.me/Komitet_rest_bot",
        ).strip(),
    )
