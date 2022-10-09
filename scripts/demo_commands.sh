#!/usr/bin/env bash

set -euo pipefail

echo "Adding a couple of sample tasks..."
tasktrail add "Write TaskTrail README examples" --tag writing --due 2022-10-10 || true
tasktrail add "Try TaskTrail on another machine" --tag sync || true

echo
echo "Current list:"
tasktrail list || true

