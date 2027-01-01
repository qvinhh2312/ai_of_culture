"""Logging an toàn quyền riêng tư — không ghi GPS khách, câu hỏi riêng hay API key."""

from __future__ import annotations

import logging

FORBIDDEN_LOG_KEYS = frozenset(
    {
        "lat",
        "lng",
        "latitude",
        "longitude",
        "gps",
        "userLocation",
        "question",
        "message",
        "apiKey",
        "authorization",
        "token",
    }
)


def sanitize_log_context(payload: dict[str, object]) -> dict[str, object]:
    """Loại bỏ các trường nhạy cảm trước khi đưa vào log."""
    return {k: "[REDACTED]" if k in FORBIDDEN_LOG_KEYS else v for k, v in payload.items()}


def configure_logging(level: str = "INFO") -> None:
    logging.basicConfig(
        level=getattr(logging, level.upper(), logging.INFO),
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )
