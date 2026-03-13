from __future__ import annotations

import runpy
from pathlib import Path


def run_lesson(path: Path) -> None:
    runpy.run_path(str(path), run_name="__main__")


def test_lessons_smoke() -> None:
    root = Path(__file__).resolve().parents[1]
    for rel in [
        "lessons/01_python_core.py",
        "lessons/02_oop_and_types.py",
        "lessons/03_io_http_errors.py",
        "lessons/04_async_concurrency.py",
        "lessons/05_agent_minimal.py",
    ]:
        run_lesson(root / rel)

