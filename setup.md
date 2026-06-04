## Installation (local)

```bash
# install uv (macOS / Linux)
curl -LsSf https://astral.sh/uv/install.sh | sh

cd fastapi-getting-started
uv sync --all-extras
```

## Copy env file

```bash
cp .env.example .env.local
# edit .env.local for your environment
```

Load env when running (uvicorn reads via pydantic-settings / dotenv in app):

```bash
export $(grep -v '^#' .env.local | xargs)  # optional shell helper
uv run api --reload
```

## Running the app

```bash
# development (auto-reload)
uv run api --reload

# production-style (no reload)
uv run api
```

## Docker

```bash
# development image
docker build -f Dockerfile.dev -t fastapi-getting-started/local:latest .

docker run -p 8000:8000 --env-file .env.local fastapi-getting-started/local:latest

# production image
docker build -f Dockerfile -t fastapi-getting-started:latest .

docker tag fastapi-getting-started:latest chrisindark/fastapi-getting-started:latest
docker push chrisindark/fastapi-getting-started:latest
```

## Tests

```bash
uv run pytest
uv run ruff check src tests
```

## Suggested next steps

- Add more apps under `src/fastapi_getting_started/apps/` (worker, scheduler, CLI).
- Promote shared code into `libs/` (config, logging, messaging).
- Wire `.env.staging` / `.env.production` and process manager (systemd, supervisord, or k8s) when you deploy.
