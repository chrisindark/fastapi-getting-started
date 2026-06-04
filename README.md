# fastapi-getting-started

**FastAPI** starter repo — a small boilerplate you can extend with APIs, workers, schedulers, and integrations over time.

Inspired by [nestjs-getting-started](https://github.com/chrisindark/nestjs-getting-started).

## Requirements

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) (recommended) or pip

## Quick start

```bash
# install dependencies (from repo root)
uv sync --all-extras

# copy env and adjust if needed
cp .env.example .env.local

# run API (dev, reload)
uv run api --reload

# or explicitly
uv run uvicorn fastapi_getting_started.apps.api.main:app --reload --host 0.0.0.0 --port 8000
```

Open [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health) and [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

## Project layout

```
src/fastapi_getting_started/
  apps/api/          # HTTP API entry (uvicorn)
  libs/config/       # settings from environment
  modules/health/    # example route module
tests/               # pytest
```

Add new **apps** (consumers, cron, CLI) and **libs** (messaging, persistence) as the project grows — same idea as the NestJS monorepo.

## Tests

```bash
uv run pytest
uv run ruff check src tests
```

## Docker

```bash
docker build -f Dockerfile.dev -t fastapi-getting-started/local:latest .
docker run -p 8000:8000 --env-file .env.local fastapi-getting-started/local:latest
```

See [setup.md](./setup.md) for deployment notes.

## License

MIT
