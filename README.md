# Telegram Bot (aiogram)

Бот ресторана на Python + aiogram 3 с быстрым масштабированием на несколько ресторанов.

## Что уже есть

- `/start`
- `/help`
- `/about`
- Deeplink для конкретного бота: `t.me/<BOT_USERNAME>?start=<BRAND_SLUG>`
- На экране всегда 3 кнопки:
  - `Связаться с рестораном` (на `MANAGER_USERNAME`)
  - `Забронировать стол` (на `BOOKING_URL`)
  - `Общий бот Комитет` (на `COMMON_BOT_URL`)
- Все настройки вынесены в `.env` (без правок кода под каждый ресторан)
- Защита от второго запуска на одной машине (`.bot.lock`)
- Проверка, что `BOT_TOKEN` действительно от `BOT_USERNAME`

## Конфиг для ресторана

Каждый бот задается только переменными в `.env`:

- `BOT_TOKEN` — токен бота из BotFather
- `BOT_USERNAME` — username бота (без `@`)
- `BRAND_SLUG` — slug deeplink (например `brussels`)
- `BRAND_NAME` — отображаемое имя в тексте бота
- `MANAGER_USERNAME` — куда ведет кнопка связи (без `@`)
- `BOOKING_URL` — ссылка на бронь
- `COMMON_BOT_URL` — ссылка на общий бот сети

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
   - `BRAND_SLUG=brussels`
   - `BRAND_NAME=Брюссель паб СПБ`
   - `MANAGER_USERNAME=Bruxelles_pub`
   - `BOOKING_URL=https://project14176199.tilda.ws/bruxellesspb#openReMarkedWidget`
   - `COMMON_BOT_URL=https://t.me/Komitet_rest_bot`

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

## Масштабирование на 12 ресторанов

Один и тот же код можно запустить как 12 отдельных ботов:

1. Создаете 12 ботов в BotFather.
2. Для каждого окружения задаете свой набор env-переменных.
3. В Render/Railway поднимаете 12 сервисов из этого же репозитория с разными env.
4. Логику меняете один раз в коде, обновление получают все боты.

## Структура

```text
.
├── bot
│   ├── config.py
│   ├── handlers
│   │   └── common.py
│   └── runtime.py
├── main.py
├── run_bot.sh
├── requirements.txt
└── .env.example
```
