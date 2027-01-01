"""Module Routing / Itineraries (chủ sở hữu: Thư + Hải — L1, G2, L3)."""

from __future__ import annotations

from fastapi import APIRouter

from app.core.errors import AppError
from app.modules.routing.planner import plan_route
from app.modules.sessions.store import get_session_store
from app.repositories.fixture_repo import get_repository
from app.schemas.contracts import (
    ItineraryConfirmRequest,
    ItineraryPreviewResponse,
    ItineraryRequest,
    SessionResponse,
)

router = APIRouter(tags=["routing"])


def _compute_itinerary(session_id: str, minutes: int) -> ItineraryPreviewResponse:
    if minutes <= 0:
        raise AppError(422, "INVALID_DURATION", "Số phút phải lớn hơn 0.")
    repo = get_repository()
    session = get_session_store().get(session_id)
    if session is None:
        raise AppError(404, "SESSION_NOT_FOUND", "Không tìm thấy phiên tham quan.")
    route = repo.get_route(session.placeId)
    if route is None:
        raise AppError(409, "NO_EXIT", "Địa điểm này chưa có sơ đồ tuyến nội khu có lối ra.")

    planned = plan_route(
        route=route,
        start_stop_id=session.currentStopId,
        max_minutes=minutes,
        visited=set(session.visited),
    )
    if planned is None:
        raise AppError(
            409,
            "NO_EXIT",
            f"Không tìm thấy tuyến có lối ra trong {minutes} phút.",
        )

    direct = plan_route(route=route, start_stop_id=session.currentStopId, max_minutes=minutes)
    delta = (
        planned.total_minutes - direct.total_minutes
        if direct and planned.steps != direct.steps
        else None
    )
    return ItineraryPreviewResponse(
        simulated=repo.simulated,
        steps=planned.steps,
        walkMinutes=planned.walk_minutes,
        visitMinutes=planned.visit_minutes,
        totalMinutes=planned.total_minutes,
        deltaMinutes=delta,
        warnings=planned.warnings,
    )


@router.post("/itineraries", response_model=ItineraryPreviewResponse)
def create_itinerary(payload: ItineraryRequest) -> ItineraryPreviewResponse:
    return _compute_itinerary(payload.sessionId, payload.minutes)


@router.post("/itineraries/preview", response_model=ItineraryPreviewResponse)
def preview_itinerary(payload: ItineraryRequest) -> ItineraryPreviewResponse:
    return _compute_itinerary(payload.sessionId, payload.minutes)


@router.post("/itineraries/confirm", response_model=SessionResponse)
def confirm_itinerary(payload: ItineraryConfirmRequest) -> SessionResponse:
    repo = get_repository()
    store = get_session_store()
    session = store.get(payload.sessionId)
    if session is None:
        raise AppError(404, "SESSION_NOT_FOUND", "Không tìm thấy phiên tham quan.")
    if session.tripVersion != payload.expectedVersion:
        raise AppError(
            409,
            "VERSION_CONFLICT",
            "Lịch trình đã được cập nhật trước đó. Vui lòng tải lại trước khi xác nhận.",
        )
    updated = store.bump_version(session.id)
    assert updated is not None
    return SessionResponse(simulated=repo.simulated, session=updated)
