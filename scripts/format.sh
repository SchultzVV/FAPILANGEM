#!/usr/bin/env bash
set -euo pipefail
uv run black src tests
uv run ruff check --fix src tests
