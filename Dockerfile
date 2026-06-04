FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir uv

COPY pyproject.toml README.md ./
COPY src ./src

RUN uv sync --no-dev

COPY . .

ARG PORT=8000
EXPOSE ${PORT}

RUN useradd --create-home --shell /bin/bash appuser
USER appuser

CMD ["uv", "run", "uvicorn", "fastapi_getting_started.apps.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
