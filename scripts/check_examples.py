"""Проверяет синтаксис JSON во всех Markdown-блоках с меткой json.

Поддерживает вложенные в списки Markdown-блоки с отступом.
Это не тест API и не валидация JSON Schema.
"""

import json
import re
import sys
from pathlib import Path

PATTERN = re.compile(r"^[ \t]*```json[ \t]*\r?\n(.*?)\r?\n[ \t]*```[ \t]*$", re.MULTILINE | re.DOTALL)


def main() -> int:
    root = Path("docs")
    if not root.is_dir():
        print("docs/ not found; run this script from repository root")
        return 1
    errors = 0
    blocks = 0
    for md_file in root.rglob("*.md"):
        text = md_file.read_text(encoding="utf-8")
        for index, block in enumerate(PATTERN.findall(text), start=1):
            blocks += 1
            try:
                json.loads(block)
            except json.JSONDecodeError as exc:
                print(f"{md_file}: JSON block #{index} invalid: {exc}")
                errors += 1
    if blocks == 0:
        print("No JSON blocks found; check the documentation")
        return 1
    if errors:
        print(f"Invalid JSON blocks: {errors}/{blocks}")
        return 1
    print(f"JSON syntax valid in {blocks} blocks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
