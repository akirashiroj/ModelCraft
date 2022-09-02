"""Command line entry point for TaskTrail.

This file will grow over time with small incremental changes.
"""

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="tasktrail",
        description="Tiny personal task tracker for the terminal.",
    )
    parser.add_argument(
        "--version",
        action="store_true",
        help="Show version and exit.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if getattr(args, "version", False):
        # Delayed import to avoid cycles later when we add more modules.
        from . import VERSION

        print(VERSION)
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":  # pragma: no cover - manual execution only
    raise SystemExit(main())

