"""Cấu hình ứng dụng đọc từ biến môi trường (không chứa khóa thật trong mã nguồn)."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

_THIS_FILE = Path(__file__).resolve()
DEFAULT_FIXTURE_PATH = (
    _THIS_FILE.parents[4] / "tests" / "fixtures" / "p1.json"
    if len(_THIS_FILE.parents) > 4
    else Path("/app/tests/fixtures/p1.json")
)


def _parse_origins(raw: str) -> list[str]:
    return [origin.strip() for origin in raw.split(",") if origin.strip()]


@dataclass(frozen=True)
class Settings:
    app_env: str = field(default_factory=lambda: os.getenv("APP_ENV", "local"))
    app_timezone: str = field(default_factory=lambda: os.getenv("APP_TIMEZONE", "Asia/Ho_Chi_Minh"))
    data_source: str = field(default_factory=lambda: os.getenv("DATA_SOURCE", "fixture"))
    fixture_path: Path = field(
        default_factory=lambda: Path(os.getenv("FIXTURE_PATH", str(DEFAULT_FIXTURE_PATH)))
    )
    database_url: str = field(
        default_factory=lambda: os.getenv(
            "DATABASE_URL", "postgresql+psycopg://vandu:vandu@localhost:5432/vandu_hue"
        )
    )
    cors_origins: list[str] = field(
        default_factory=lambda: _parse_origins(
            os.getenv("CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173")
        )
    )
    llm_provider: str = field(default_factory=lambda: os.getenv("LLM_PROVIDER", "none"))
    llm_api_key: str = field(default_factory=lambda: os.getenv("LLM_API_KEY", ""))
    embedding_dim: int = field(default_factory=lambda: int(os.getenv("EMBEDDING_DIM", "1536")))
    log_level: str = field(default_factory=lambda: os.getenv("LOG_LEVEL", "INFO"))


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
