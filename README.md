# Monkey Test

Technical test for MonkeyPatch

## Linter

I used Ruff for code checking and linting.

```bash
uv run ruff check
uv run ruff format
```

## Run code

### Run with uv

```bash
# Use uv to sync dependencies
# If not available : pip install uv
uv sync
uv run fastapi dev src/app/main.py
```

### With Docker

```bash
docker build -t monkey-test-api .
docker run -e PYTHONUNBUFFERED=1 -p 8000:8000 monkey-test-api
```

## Run script to test API

```bash
uv run scripts/tractor_interactions.py
```
