FROM python:3.12-slim

WORKDIR /app

RUN python -m pip install uv
COPY pyproject.toml ./
COPY uv.lock ./

RUN uv sync --no-dev

COPY src/ src/
COPY main.py ./

EXPOSE 8000

CMD ["uv", "run", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]