"""Định dạng lỗi thống nhất theo SRS mục 7 và docs/contracts/p1.md."""

from __future__ import annotations

import uuid
from dataclasses import dataclass

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


@dataclass
class AppError(Exception):
    status_code: int
    code: str
    message: str


def build_trace_id(request: Request | None = None) -> str:
    if request is not None:
        existing = request.headers.get("x-trace-id")
        if existing:
            return existing
        state_trace = getattr(request.state, "trace_id", None)
        if state_trace:
            return str(state_trace)
    return uuid.uuid4().hex[:16]


def error_response(
    status_code: int, code: str, message: str, trace_id: str | None = None
) -> JSONResponse:
    return JSONResponse(
        status_code=status_code,
        content={
            "error": {
                "code": code,
                "message": message,
                "traceId": trace_id or uuid.uuid4().hex[:16],
            }
        },
    )


def register_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(AppError)
    async def handle_app_error(request: Request, exc: AppError) -> JSONResponse:
        return error_response(exc.status_code, exc.code, exc.message, build_trace_id(request))
