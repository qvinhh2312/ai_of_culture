"""Kiểm thử hợp đồng P1 cho API (chạy trực tiếp được với pytest, không cần httpx)."""

from __future__ import annotations

import pytest

from app.core.errors import AppError
from app.core.logging import sanitize_log_context
from app.core.normalization import normalize_vi
from app.modules.agent.router import chat_with_guide
from app.modules.places.router import get_place_detail, list_places
from app.modules.routing.router import create_itinerary, preview_itinerary
from app.modules.search.router import search_places
from app.modules.sessions.router import create_session, delete_session
from app.schemas.contracts import ChatRequest, ItineraryRequest, SessionCreateRequest


def test_normalize_vietnamese() -> None:
    assert normalize_vi("Chùa Thiên Mụ") == "chua thien mu"
    assert normalize_vi("  Đại   Nội Huế  ") == "dai noi hue"


def test_list_and_get_places_matches_p1_fixture() -> None:
    res = list_places()
    assert res.simulated is True
    assert sorted(p.id for p in res.places) == ["D01", "D02", "H01"]

    d01 = get_place_detail("D01")
    assert d01.place.id == "D01"

    h01 = get_place_detail("H01")
    assert h01.place.schedule is not None
    assert h01.place.schedule.status == "unconfirmed"
    assert h01.place.schedule.date is None

    with pytest.raises(AppError) as exc_info:
        get_place_detail("D99")
    assert exc_info.value.status_code == 404
    assert exc_info.value.code == "PLACE_NOT_FOUND"


def test_search_accent_insensitive_and_type_filter() -> None:
    res = search_places(q="thien mu", type="monument", area=None, topic=None)
    assert [p.id for p in res.places] == ["D02"]

    empty = search_places(q="khong ton tai", type=None, area=None, topic=None)
    assert empty.places == []


def test_session_isolation_and_unsourced_chat_keeps_step() -> None:
    s1 = create_session(SessionCreateRequest(placeId="D01", mode="remote")).session
    s2 = create_session(SessionCreateRequest(placeId="D01", mode="remote")).session
    assert s1.id != s2.id
    assert s1.currentStopId == "S1"

    chat = chat_with_guide(ChatRequest(sessionId=s1.id, question="Ai xây công trình này?"))
    assert chat.answer.status == "insufficient_evidence"
    assert chat.answer.citations == []
    assert chat.currentStopId == "S1"

    delete_session(s1.id)
    delete_session(s2.id)


def test_itinerary_30_and_10_minutes() -> None:
    full = create_itinerary(ItineraryRequest(sessionId="mock-session", minutes=30))
    assert full.simulated is True
    assert full.steps == ["S1", "S2", "EXIT"]
    assert full.walkMinutes == 14
    assert full.visitMinutes == 10
    assert full.totalMinutes == 24

    short = preview_itinerary(ItineraryRequest(sessionId="mock-session", minutes=10))
    assert short.steps == ["S1", "EXIT"]
    assert short.walkMinutes == 8
    assert short.totalMinutes == 8

    with pytest.raises(AppError) as exc_info:
        preview_itinerary(ItineraryRequest(sessionId="mock-session", minutes=5))
    assert exc_info.value.status_code == 409
    assert exc_info.value.code == "NO_EXIT"


def test_sanitize_log_context_redacts_sensitive_fields() -> None:
    cleaned = sanitize_log_context(
        {"traceId": "abc", "lat": 16.47, "lng": 107.57, "question": "secret", "apiKey": "k"}
    )
    assert cleaned["traceId"] == "abc"
    assert cleaned["lat"] == "[REDACTED]"
    assert cleaned["lng"] == "[REDACTED]"
    assert cleaned["question"] == "[REDACTED]"
    assert cleaned["apiKey"] == "[REDACTED]"
