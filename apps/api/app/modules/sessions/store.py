"""Kho lưu phiên cách ly trong bộ nhớ cho P1–P2 (chủ sở hữu: Hải — A2, G4).

Mỗi phiên độc lập theo sessionId, không dùng chung lịch sử giữa các phiên.
Chuyển sang PostgreSQL/Redis ở P3–P4 khi Bách chốt hạ tầng.
"""

from __future__ import annotations

import uuid

from app.schemas.contracts import (
    PreferenceDepth,
    PreferenceTopic,
    SessionMode,
    SessionUpdateRequest,
    TourSession,
)


class InMemorySessionStore:
    def __init__(self) -> None:
        self._sessions: dict[str, TourSession] = {}

    def seed_mock_session(self) -> None:
        if "mock-session" not in self._sessions:
            self._sessions["mock-session"] = TourSession(
                id="mock-session",
                placeId="D01",
                mode="remote",
                state="paused",
                currentStopId="S1",
                visited=["S1"],
            )

    def create(
        self,
        place_id: str,
        mode: SessionMode,
        initial_stop_id: str = "S1",
        preferred_topic: PreferenceTopic = "history",
        preferred_depth: PreferenceDepth = "summary",
    ) -> TourSession:
        session = TourSession(
            id=f"sess-{uuid.uuid4().hex[:12]}",
            placeId=place_id,
            mode=mode,
            state="active",
            currentStopId=initial_stop_id,
            visited=[initial_stop_id],
            preferredTopic=preferred_topic,
            preferredDepth=preferred_depth,
        )
        self._sessions[session.id] = session
        return session

    def get(self, session_id: str) -> TourSession | None:
        return self._sessions.get(session_id)

    def update(self, session_id: str, patch: SessionUpdateRequest) -> TourSession | None:
        session = self._sessions.get(session_id)
        if session is None:
            return None
        visited = list(session.visited)
        current_stop = session.currentStopId
        if patch.currentStopId:
            current_stop = patch.currentStopId
            if current_stop not in visited:
                visited.append(current_stop)
        dismissed = list(session.dismissedPrompts)
        if patch.dismissedPromptId and patch.dismissedPromptId not in dismissed:
            dismissed.append(patch.dismissedPromptId)
        updated = session.model_copy(
            update={
                "state": patch.state or session.state,
                "currentStopId": current_stop,
                "visited": visited,
                "preferredTopic": patch.preferredTopic or session.preferredTopic,
                "preferredDepth": patch.preferredDepth or session.preferredDepth,
                "dismissedPrompts": dismissed,
            }
        )
        self._sessions[session_id] = updated
        return updated

    def bump_version(self, session_id: str) -> TourSession | None:
        session = self._sessions.get(session_id)
        if session is None:
            return None
        updated = session.model_copy(update={"tripVersion": session.tripVersion + 1})
        self._sessions[session_id] = updated
        return updated

    def delete(self, session_id: str) -> bool:
        return self._sessions.pop(session_id, None) is not None


_store = InMemorySessionStore()
_store.seed_mock_session()


def get_session_store() -> InMemorySessionStore:
    return _store
