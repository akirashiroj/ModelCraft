"""Command line entry point for TaskTrail.

This file will grow over time with small incremental changes.
"""

import argparse
from typing import Sequence

from . import VERSION
from . import storage
from .formatting import format_task_line
from .completion import complete_by_id


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="tasktrail",
        description="Tiny personal task tracker for the terminal.",
    )
    subparsers = parser.add_subparsers(dest="command")

    parser.add_argument(
        "--version",
        action="store_true",
        help="Show version and exit.",
    )

    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Short description of the task")
    add_parser.add_argument("--tag", help="Optional tag", default=None)
    add_parser.add_argument("--due", help="Optional due date (YYYY-MM-DD)", default=None)

    subparsers.add_parser("list", help="List current tasks")

    complete_parser = subparsers.add_parser("done", help="Mark a task as done")
    complete_parser.add_argument("identifier", help="Identifier of the task to complete")

    return parser


def _handle_add(args: argparse.Namespace) -> int:
    tasks = storage.load_tasks()
    identifier = storage.next_identifier(tasks)
    tasks.append(
        storage.Task(
            identifier=identifier,
            title=args.title,
            tag=args.tag,
            due=args.due,
        )
    )
    storage.save_tasks(tasks)
    print(f"[{identifier}] {args.title}")
    return 0


def _handle_list() -> int:
    tasks = storage.load_tasks()
    if not tasks:
        print("No tasks yet.")
        return 0
    for task in tasks:
        print(format_task_line(task))
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if getattr(args, "version", False):
        print(VERSION)
        return 0

    if args.command == "add":
        return _handle_add(args)

    if args.command == "list":
        return _handle_list()

    if args.command == "done":
        if not complete_by_id(args.identifier):
            print(f"No task with id {args.identifier} found.")
            return 1
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":  # pragma: no cover - manual execution only
    raise SystemExit(main())
