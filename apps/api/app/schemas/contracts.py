"""Hợp đồng dữ liệu JSON camelCase đối chiếu docs/contracts/p1.md."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

PlaceType = Literal["monument", "temple", "pagoda", "festival"]
SessionMode = Literal["onsite", "remote"]
GuidanceState = Literal["active", "paused", "stopped"]
PreferenceTopic = Literal["history", "architecture"]
PreferenceDepth = Literal["summary", "detail"]
ScheduleStatus = Literal["confirmed", "postponed", "unconfirmed"]


class Location(BaseModel):
    lat: float = Field(ge=-90, le=90)
    lng: float = Field(ge=-180, le=180)


class SourceRef(BaseModel):
    id: str
    title: str
    url: str
    status: Literal["approved", "pending_review", "revoked"] = "approved"


class Citation(BaseModel):
    sourceId: str
    excerpt: str


class FestivalSchedule(BaseModel):
    year: int
    status: ScheduleStatus
    date: str | None = None
    period: str | None = None


class Place(BaseModel):
    id: str
    name: str
    type: PlaceType
    location: Location
    area: str | None = None
    topics: list[str] = Field(default_factory=list)
    description: str | None = None
    media: list[dict[str, object]] = Field(default_factory=list)
    reviews: list[dict[str, object]] = Field(default_factory=list)
    sources: list[SourceRef] = Field(default_factory=list)
    schedule: FestivalSchedule | None = None


class PlacesResponse(BaseModel):
    simulated: bool
    places: list[Place]


class PlaceDetailResponse(BaseModel):
    simulated: bool
    place: Place


class RouteStop(BaseModel):
    id: str
    visitMinutes: int = Field(ge=0)


class RouteEdge(BaseModel):
    from_stop: str = Field(alias="from")
    to: str
    minutes: int = Field(gt=0)

    model_config = {"populate_by_name": True}


class RouteGraph(BaseModel):
    placeId: str
    stops: list[RouteStop]
    edges: list[RouteEdge]


class SessionCreateRequest(BaseModel):
    placeId: str
    mode: SessionMode = "remote"
    preferredTopic: PreferenceTopic = "history"
    preferredDepth: PreferenceDepth = "summary"


class SessionUpdateRequest(BaseModel):
    state: GuidanceState | None = None
    currentStopId: str | None = None
    preferredTopic: PreferenceTopic | None = None
    preferredDepth: PreferenceDepth | None = None
    dismissedPromptId: str | None = None


class TourSession(BaseModel):
    id: str
    placeId: str
    mode: SessionMode
    state: GuidanceState
    currentStopId: str
    visited: list[str]
    preferredTopic: PreferenceTopic = "history"
    preferredDepth: PreferenceDepth = "summary"
    dismissedPrompts: list[str] = Field(default_factory=list)
    tripVersion: int = 1


class SessionResponse(BaseModel):
    simulated: bool
    session: TourSession


class ChatRequest(BaseModel):
    sessionId: str
    question: str = Field(min_length=1, max_length=1000)


class AgentAnswer(BaseModel):
    status: Literal["answered", "insufficient_evidence", "clarification_needed"]
    text: str
    citations: list[Citation] = Field(default_factory=list)


class ChatResponse(BaseModel):
    simulated: bool
    sessionId: str
    currentStopId: str
    answer: AgentAnswer


class ItineraryRequest(BaseModel):
    sessionId: str
    minutes: int = Field(gt=0, le=480)


class ItineraryPreviewResponse(BaseModel):
    simulated: bool
    steps: list[str]
    walkMinutes: int
    visitMinutes: int
    totalMinutes: int
    deltaMinutes: int | None = None
    warnings: list[str] = Field(default_factory=list)


class ItineraryConfirmRequest(BaseModel):
    sessionId: str
    expectedVersion: int = Field(ge=1)
    steps: list[str]
    walkMinutes: int = Field(ge=0)
    visitMinutes: int = Field(ge=0)
    totalMinutes: int = Field(ge=0)
