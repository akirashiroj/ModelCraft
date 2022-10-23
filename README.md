# TaskTrail

TaskTrail is a small solo side project to track personal tasks and lightweight goals from the command line.

The idea is to keep the code simple and focused on everyday use.

## Features

- Task list stored in a local JSON file under the home directory
- Commands for adding, listing, and completing tasks
- Optional tags and due dates for quick filtering later on
- A couple of tests and a tiny demo script

## Basic usage

Add a task:

```bash
tasktrail add "Write TaskTrail README examples" --tag writing --due 2022-10-10
```

List current tasks:

```bash
tasktrail list
```

Mark a task as done:

```bash
tasktrail done 1
```

There is also a `scripts/demo_commands.sh` helper that wires a tiny flow together.
