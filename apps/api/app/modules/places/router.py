"""Module Places (chủ sở hữu: Bách — G1 API, M1/M3/M4)."""

from __future__ import annotations

from fastapi import APIRouter

from app.core.errors import AppError
from app.repositories.fixture_repo import get_repository
from app.schemas.contracts import PlaceDetailResponse, PlacesResponse

router = APIRouter(tags=["places"])


@router.get("/places", response_model=PlacesResponse)
def list_places() -> PlacesResponse:
    repo = get_repository()
    return PlacesResponse(simulated=repo.simulated, places=repo.list_places())


@router.get("/places/{place_id}", response_model=PlaceDetailResponse)
def get_place_detail(place_id: str) -> PlaceDetailResponse:
    repo = get_repository()
    place = repo.get_place(place_id)
    if place is None:
        raise AppError(
            status_code=404,
            code="PLACE_NOT_FOUND",
            message="Không tìm thấy địa điểm.",
        )
    return PlaceDetailResponse(simulated=repo.simulated, place=place)
