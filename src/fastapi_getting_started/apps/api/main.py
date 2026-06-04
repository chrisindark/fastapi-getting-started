import argparse

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from fastapi_getting_started.libs.config import get_settings
from fastapi_getting_started.modules.health import router as health_router

settings = get_settings()

app = FastAPI(title=settings.app_name, version="0.0.1")
app.include_router(health_router)

if settings.cors_origin_list:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origin_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )


def run() -> None:
    parser = argparse.ArgumentParser(description="Run the fastapi-getting-started API")
    parser.add_argument("--reload", action="store_true", help="Enable auto-reload (development)")
    args = parser.parse_args()

    uvicorn.run(
        "fastapi_getting_started.apps.api.main:app",
        host=settings.app_host,
        port=settings.app_port,
        reload=args.reload,
        log_level=settings.log_level,
    )


if __name__ == "__main__":
    run()
