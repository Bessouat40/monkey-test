# Monkey Test

Technical test for MonkeyPatch

## Run code

### Run with uv

```bash
# Use uv to sync dependencies
# If not available : pip install uv
uv sync
uv run fastapi dev
```

### With Docker

```bash
docker run -e PYTHONUNBUFFERED=1 -p 8000:8000 monkey-test-api
```

## Run script to test API

```bash
uv run tractor_interactions.py
```
