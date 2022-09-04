"""Simple JSON-backed storage for TaskTrail tasks.

The goal is to keep this intentionally tiny and easy to reason about.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any


DEFAULT_PATH = Path.home() / ".tasktrail" / "tasks.json"


@dataclass
class Task:
    identifier: str
    title: str
    done: bool = False
    tag: str | None = None
    due: str | None = None  # ISO date string for now


def _ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def load_tasks(path: Path | None = None) -> list[Task]:
    target = path or DEFAULT_PATH
    if not target.exists():
        return []
    raw = json.loads(target.read_text(encoding="utf8"))
    tasks: list[Task] = []
    for item in raw:
        tasks.append(Task(**item))
    return tasks


def save_tasks(tasks: list[Task], path: Path | None = None) -> None:
    target = path or DEFAULT_PATH
    _ensure_parent(target)
    payload: list[dict[str, Any]] = [asdict(t) for t in tasks]
    target.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf8")


def next_identifier(tasks: list[Task]) -> str:
    if not tasks:
        return "1"
    try:
        numeric = [int(t.identifier) for t in tasks]
    except ValueError:
        return str(len(tasks) + 1)
    return str(max(numeric) + 1)

