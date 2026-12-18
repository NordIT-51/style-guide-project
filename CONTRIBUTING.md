# Как внести вклад в стайлгайд

## Предложение изменения

1. Создайте ветку от актуальной `main`, например `git switch -c docs/improve-guidelines`.
2. Укажите причину изменения и идентификаторы затронутых правил.
3. Исправьте правила и связанные примеры; если меняется поведение проверки, обновите скрипты и инструкции.
4. Пройдите локальные проверки из следующего раздела.
5. Откройте Pull Request в `main`. Приложите описание изменений, результаты проверок и, при необходимости, снимки экрана.

## Коммиты

Формат Conventional Commits: `<type>(<scope>): <описание>`. Область (`scope`) необязательна.

Примеры:

- `docs(api): clarify error response fields`
- `fix(examples): align booking timestamps`
- `ci: pin markdownlint version`

Типичные типы: `docs`, `fix`, `ci`, `test`, `chore`.

## Ревью

Автор отвечает на комментарии и вносит изменения отдельными коммитами. Ревьюер проверяет правила, примеры, доступность текста, сборку и внутренние ссылки. Слияние проводится после успешного CI и согласования замечаний. Номер правила указывают в замечании, когда это возможно.

## Локальная сборка и проверки

Требуются Python 3.12+, Node.js 20+ и Git.

**Windows PowerShell (VS Code):**

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
npm install -g markdownlint-cli2@0.23.3
markdownlint-cli2 "docs/**/*.md" "README.md" "CONTRIBUTING.md"
.venv\Scripts\python.exe scripts/check_examples.py
.venv\Scripts\python.exe -m mkdocs build --strict
.venv\Scripts\python.exe -m mkdocs serve
```

**Linux / macOS:**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
npm install -g markdownlint-cli2@0.23.3
markdownlint-cli2 "docs/**/*.md" "README.md" "CONTRIBUTING.md"
.venv/bin/python scripts/check_examples.py
.venv/bin/python -m mkdocs build --strict
.venv/bin/python -m mkdocs serve
```

Проверка JSON подтверждает только синтаксическую корректность блоков `json`. Демонстрационные HTTP-запросы не выполняются.

## Добавление раздела

1. Создайте `.md` в `docs/guide/` с одним заголовком H1.
2. Назначьте уникальные идентификаторы правил, укажите обязательность, примеры и способ проверки.
3. Добавьте страницу в `nav` файла `mkdocs.yml`.
4. Обновите связанные страницы, [историю изменений](docs/changelog.md) и, если необходимо, тестовые примеры.
5. Пройдите проверки и откройте PR.
