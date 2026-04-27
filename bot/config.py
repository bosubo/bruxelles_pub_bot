from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    bot_token: str
    bot_username: str


def get_bot_username() -> str:
    return os.getenv("BOT_USERNAME", "Bruxelles_pubSPB_bot").lstrip("@")


def get_settings() -> Settings:
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise RuntimeError(
            "BOT_TOKEN is not set. Create .env file based on .env.example"
        )
    return Settings(
        bot_token=token,
        bot_username=get_bot_username(),
    )
