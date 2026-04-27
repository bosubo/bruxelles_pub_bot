# Telegram Bot (aiogram)

Базовый шаблон Telegram-бота на Python + aiogram 3.

## Что уже есть

- `/start`
- `/help`
- `/restaurants`
- Deeplink-переход в конкретный ресторан: `t.me/Bruxelles_pubSPB_bot?start=restaurant_slug`
- На экране ресторана 3 кнопки:
  - `Связаться с рестораном`
  - `Забронировать стол`
  - `Общий бот Комитет`
- Список ресторанов и готовые deeplink-ссылки
- Загрузка токена и username бота из `.env`
- Защита от второго запуска на одной машине (`.bot.lock`)
- Проверка, что `BOT_TOKEN` действительно от `BOT_USERNAME`

## Как добавить ресторан

Отредактируй файл `bot/data/restaurants.py` и добавь запись в `RESTAURANTS`:

- `slug` — короткий id для deeplink (например `brussels`)
- `name` — имя ресторана
- `channel_url` — ссылка на Telegram-канал ресторана
- `manager_username` — username менеджера/официального аккаунта (без `@`)
- `booking_url` — ссылка на бронь (сайт/бот/чат)

## Быстрый старт

1. Создай и активируй виртуальное окружение:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Установи зависимости:

```bash
pip install -r requirements.txt
```

3. Создай `.env`:

```bash
cp .env.example .env
```

4. Вставь параметры бота в `.env`:
   - `BOT_TOKEN=...`
   - `BOT_USERNAME=Bruxelles_pubSPB_bot`

5. Запуск:

```bash
./run_bot.sh
```

Если скрипт недоступен, можно так:

```bash
source .venv/bin/activate
python3 main.py
```

## Важно для команды

- Запускайте бота только в одном месте одновременно.
- Если запустить второй процесс, бот завершится с ошибкой о lock-файле.
- Если в `.env` указан не тот `BOT_USERNAME` для токена, бот не стартует и покажет явную ошибку.

## Структура

```text
.
├── bot
│   ├── config.py
│   ├── data
│   │   └── restaurants.py
│   ├── handlers
│   │   └── common.py
│   └── runtime.py
├── main.py
├── run_bot.sh
├── requirements.txt
└── .env.example
```
