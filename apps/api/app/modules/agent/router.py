"""Module Agent / RAG hỏi đáp có nguồn (chủ sở hữu: Hoàng Minh + Cao — A1, A3, G3).

Nguyên tắc: chỉ trả lời dựa trên nguồn đã duyệt (status='approved').
Khi chưa có nguồn hoặc chưa cấu hình LLM, luôn trả insufficient_evidence.
"""

from __future__ import annotations

from fastapi import APIRouter

from app.core.errors import AppError
from app.modules.sessions.store import get_session_store
from app.repositories.fixture_repo import get_repository
from app.schemas.contracts import ChatRequest, ChatResponse

router = APIRouter(tags=["agent"])


@router.post("/chat", response_model=ChatResponse)
def chat_with_guide(payload: ChatRequest) -> ChatResponse:
    repo = get_repository()
    store = get_session_store()
    session = store.get(payload.sessionId)
    if session is None:
        raise AppError(
            status_code=404,
            code="SESSION_NOT_FOUND",
            message="Không tìm thấy phiên tham quan.",
        )

    place = repo.get_place(session.placeId)
    approved_sources = (
        [src for src in place.sources if src.status == "approved"] if place else []
    )
    if not approved_sources:
        answer = repo.get_fallback_answer()
    else:
        # TODO (P3): Hoàng Minh + Cao nối retriever lọc theo preferredTopic/preferredDepth.
        answer = repo.get_fallback_answer()

    # Giữ nguyên currentStopId khi khách hỏi xen giữa (A2).
    return ChatResponse(
        simulated=repo.simulated,
        sessionId=session.id,
        currentStopId=session.currentStopId,
        answer=answer,
    )
