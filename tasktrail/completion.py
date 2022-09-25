"""Mark tasks as completed.

For now completion is driven purely by the identifier string.
"""

from __future__ import annotations

from . import storage


def complete_by_id(identifier: str) -> bool:
    tasks = storage.load_tasks()
    updated = False
    for task in tasks:
        if task.identifier == identifier:
            if not task.done:
                task.done = True
            updated = True
            break
    if updated:
        storage.save_tasks(tasks)
    return updated

