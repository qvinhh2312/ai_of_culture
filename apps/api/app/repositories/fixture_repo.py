"""Repository đọc bộ mẫu tests/fixtures/p1.json (simulated=true)."""

from __future__ import annotations

import json
from pathlib import Path

from app.core.config import get_settings
from app.schemas.contracts import AgentAnswer, Place, RouteGraph


class FixtureRepository:
    def __init__(self, fixture_path: Path | None = None) -> None:
        self._path = fixture_path or get_settings().fixture_path
        raw = json.loads(self._path.read_text(encoding="utf-8"))
        self._simulated = bool(raw.get("simulated", True))
        self._places = [Place.model_validate(item) for item in raw.get("places", [])]
        self._places_by_id = {place.id: place for place in self._places}
        route_raw = raw.get("route")
        self._routes: dict[str, RouteGraph] = {}
        if route_raw:
            route = RouteGraph.model_validate(route_raw)
            self._routes[route.placeId] = route
        self._fallback_answer = AgentAnswer.model_validate(
            raw.get(
                "answer",
                {
                    "status": "insufficient_evidence",
                    "text": "Chưa đủ nguồn để trả lời.",
                    "citations": [],
                },
            )
        )

    @property
    def simulated(self) -> bool:
        return self._simulated

    def list_places(self) -> list[Place]:
        return list(self._places)

    def get_place(self, place_id: str) -> Place | None:
        return self._places_by_id.get(place_id)

    def get_route(self, place_id: str) -> RouteGraph | None:
        return self._routes.get(place_id)

    def get_fallback_answer(self) -> AgentAnswer:
        return self._fallback_answer


_repo_instance: FixtureRepository | None = None


def get_repository() -> FixtureRepository:
    global _repo_instance
    if _repo_instance is None:
        settings = get_settings()
        if settings.data_source != "fixture":
            raise NotImplementedError(
                f"DATA_SOURCE={settings.data_source!r} chưa được nối Postgres. "
                "Tạm dùng DATA_SOURCE=fixture cho P1."
            )
        _repo_instance = FixtureRepository(settings.fixture_path)
    return _repo_instance
