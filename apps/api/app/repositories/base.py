"""Giao diện repository để dễ chuyển đổi fixture <-> PostgreSQL."""

from __future__ import annotations

from typing import Protocol

from app.schemas.contracts import AgentAnswer, Place, RouteGraph


class ContentRepository(Protocol):
    @property
    def simulated(self) -> bool: ...

    def list_places(self) -> list[Place]: ...

    def get_place(self, place_id: str) -> Place | None: ...

    def get_route(self, place_id: str) -> RouteGraph | None: ...

    def get_fallback_answer(self) -> AgentAnswer: ...
