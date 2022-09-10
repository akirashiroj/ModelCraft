"""Formatting helpers for TaskTrail output.

These are deliberately tiny and focused so they can be tweaked over time.
"""

from __future__ import annotations

from .storage import Task


def format_task_line(task: Task) -> str:
    status = "x" if task.done else " "
    extras: list[str] = []
    if task.tag:
        extras.append(f"#{task.tag}")
    if task.due:
        extras.append(f"due {task.due}")
    trailer = f" ({', '.join(extras)})" if extras else ""
    return f"[{status}] {task.identifier}. {task.title}{trailer}"

