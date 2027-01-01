"""Module Search (chủ sở hữu: Hoàng Minh — M2).

Không nhận hoặc lưu tọa độ GPS khách; lọc khoảng cách thực hiện phía client.
"""

from __future__ import annotations

from fastapi import APIRouter, Query

from app.core.normalization import normalize_vi
from app.repositories.fixture_repo import get_repository
from app.schemas.contracts import Place, PlaceType, PlacesResponse

router = APIRouter(tags=["search"])


def filter_places(
    places: list[Place],
    q: str | None = None,
    place_type: PlaceType | None = None,
    area: str | None = None,
    topic: str | None = None,
) -> list[Place]:
    norm_q = normalize_vi(q or "")
    norm_area = normalize_vi(area or "")
    norm_topic = normalize_vi(topic or "")

    results: list[Place] = []
    for place in places:
        if place_type and place.type != place_type:
            continue
        if norm_area and normalize_vi(place.area or "") != norm_area:
            continue
        if norm_topic and not any(normalize_vi(t) == norm_topic for t in place.topics):
            continue
        if norm_q and norm_q not in normalize_vi(place.name):
            continue
        results.append(place)
    return results


@router.get("/search", response_model=PlacesResponse)
def search_places(
    q: str | None = Query(default=None, max_length=120),
    type: PlaceType | None = Query(default=None),
    area: str | None = Query(default=None, max_length=80),
    topic: str | None = Query(default=None, max_length=80),
) -> PlacesResponse:
    repo = get_repository()
    matched = filter_places(
        repo.list_places(),
        q=q,
        place_type=type,
        area=area,
        topic=topic,
    )
    return PlacesResponse(simulated=repo.simulated, places=matched)
