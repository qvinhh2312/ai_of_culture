"""Điểm khởi chạy FastAPI cho backend Văn Du Huế (/api/v1)."""

from __future__ import annotations

import logging
import time
import uuid

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.core.errors import register_error_handlers
from app.core.logging import configure_logging, sanitize_log_context
from app.modules.agent.router import router as agent_router
from app.modules.places.router import router as places_router
from app.modules.routing.router import router as routing_router
from app.modules.search.router import router as search_router
from app.modules.sessions.router import router as sessions_router
from app.repositories.fixture_repo import get_repository

logger = logging.getLogger("vandu.api")


def create_app() -> FastAPI:
    settings = get_settings()
    configure_logging(settings.log_level)

    app = FastAPI(
        title="Văn Du Huế API",
        version="0.1.0",
        description="API khung cho hai sprint đầu (02–12/01/2027) — 14 mã yêu cầu.",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["GET", "POST", "PATCH", "DELETE", "OPTIONS"],
        allow_headers=["*"],
    )

    @app.middleware("http")
    async def trace_and_privacy_log(request: Request, call_next):
        trace_id = request.headers.get("x-trace-id") or uuid.uuid4().hex[:16]
        request.state.trace_id = trace_id
        start = time.perf_counter()
        response = await call_next(request)
        duration_ms = round((time.perf_counter() - start) * 1000, 1)
        response.headers["x-trace-id"] = trace_id
        # Không ghi query string hay request body để tránh lộ tọa độ GPS/câu hỏi riêng.
        logger.info(
            "%s",
            sanitize_log_context(
                {
                    "traceId": trace_id,
                    "method": request.method,
                    "path": request.url.path,
                    "status": response.status_code,
                    "durationMs": duration_ms,
                }
            ),
        )
        return response

    register_error_handlers(app)

    @app.get("/api/v1/health", tags=["system"])
    def health() -> dict[str, object]:
        repo = get_repository()
        return {
            "status": "ok",
            "dataSource": settings.data_source,
            "simulated": repo.simulated,
            "timezone": settings.app_timezone,
        }

    api_prefix = "/api/v1"
    app.include_router(places_router, prefix=api_prefix)
    app.include_router(search_router, prefix=api_prefix)
    app.include_router(sessions_router, prefix=api_prefix)
    app.include_router(agent_router, prefix=api_prefix)
    app.include_router(routing_router, prefix=api_prefix)

    return app


app = create_app()
