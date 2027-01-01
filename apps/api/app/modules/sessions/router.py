"""Module Sessions (chủ sở hữu: Hải — A2, G4)."""

from __future__ import annotations

from fastapi import APIRouter, Response

from app.core.errors import AppError
from app.modules.sessions.store import get_session_store
from app.repositories.fixture_repo import get_repository
from app.schemas.contracts import (
    SessionCreateRequest,
    SessionResponse,
    SessionUpdateRequest,
)

router = APIRouter(tags=["sessions"])


@router.post("/sessions", response_model=SessionResponse, status_code=201)
def create_session(payload: SessionCreateRequest) -> SessionResponse:
    repo = get_repository()
    place = repo.get_place(payload.placeId)
    if place is None:
        raise AppError(
            status_code=404,
            code="PLACE_NOT_FOUND",
            message="Không tìm thấy địa điểm.",
        )
    route = repo.get_route(payload.placeId)
    initial_stop = route.stops[0].id if route and route.stops else "S1"
    session = get_session_store().create(
        place_id=payload.placeId,
        mode=payload.mode,
        initial_stop_id=initial_stop,
        preferred_topic=payload.preferredTopic,
        preferred_depth=payload.preferredDepth,
    )
    return SessionResponse(simulated=repo.simulated, session=session)


@router.get("/sessions/{session_id}", response_model=SessionResponse)
def get_session(session_id: str) -> SessionResponse:
    repo = get_repository()
    session = get_session_store().get(session_id)
    if session is None:
        raise AppError(
            status_code=404,
            code="SESSION_NOT_FOUND",
            message="Không tìm thấy phiên tham quan.",
        )
    return SessionResponse(simulated=repo.simulated, session=session)


@router.patch("/sessions/{session_id}", response_model=SessionResponse)
def update_session(session_id: str, payload: SessionUpdateRequest) -> SessionResponse:
    repo = get_repository()
    session = get_session_store().update(session_id, payload)
    if session is None:
        raise AppError(
            status_code=404,
            code="SESSION_NOT_FOUND",
            message="Không tìm thấy phiên tham quan.",
        )
    return SessionResponse(simulated=repo.simulated, session=session)


@router.delete("/sessions/{session_id}", status_code=204)
def delete_session(session_id: str) -> Response:
    deleted = get_session_store().delete(session_id)
    if not deleted:
        raise AppError(
            status_code=404,
            code="SESSION_NOT_FOUND",
            message="Không tìm thấy phiên tham quan.",
        )
    return Response(status_code=204)
