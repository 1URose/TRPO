"""Запуск тестов TDD и сохранение фактического результата."""

import os
import subprocess
import sys
from pathlib import Path


if len(sys.argv) != 2:
    raise SystemExit("Укажите имя лога, например 01_red")

log_name = sys.argv[1]
log_path = Path("LR4/tdd15/history") / f"{log_name}.txt"

env = os.environ.copy()
env["PYTHONIOENCODING"] = "utf-8"

result = subprocess.run(
    [
        sys.executable,
        "-X", "utf8",
        "-m", "unittest", "discover",
        "-s", "LR4/tdd15/tests",
        "-p", "test_*.py",
        "-v",
    ],
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
    encoding="utf-8",
    errors="replace",
    env=env,
)

log_path.write_text(result.stdout, encoding="utf-8")
print(result.stdout, end="")
print(f"Код завершения: {result.returncode}")
print(f"Лог сохранён: {log_path}")

sys.exit(result.returncode)
