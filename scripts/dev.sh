#!/usr/bin/env bash
set -euo pipefail
export PYTHONUNBUFFERED=1
export UV_NO_SYNC=0
uv run uvicorn src.app.main:app --host 0.0.0.0 --port 8000 --reload
