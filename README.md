# Стайлгайд документации Booking API

Руководство по стилю для внешней документации **учебного REST API сервиса бронирования переговорных комнат** (версия 1.0.0).

- [Опубликованный сайт](https://nordit-51.github.io/style-guide-project/)
- [Правила](docs/guide/index.md)
- [Примеры](docs/examples/quickstart.md)
- [Как предложить изменение](CONTRIBUTING.md)

> Все HTTP-запросы используют демонстрационный домен `api.example.test`. Это **не действующий сервер**, поэтому примеры иллюстрируют формат API, а не гарантируют фактический ответ. Скрипт проверки контролирует синтаксис JSON, но не исполняет HTTP-запросы и не проверяет контракт.

## Локальный запуск

```bash
python -m venv .venv
python -m pip install -r requirements.txt
npm install -g markdownlint-cli2@0.23.3
markdownlint-cli2 "docs/**/*.md" "README.md" "CONTRIBUTING.md"
python scripts/check_examples.py
mkdocs build --strict
mkdocs serve
```

В Windows PowerShell для установки пакетов используйте `python -m pip`; активация виртуального окружения не обязательна, если запускать команды через `.venv/Scripts/python.exe`. Подробности в [CONTRIBUTING.md](CONTRIBUTING.md).
