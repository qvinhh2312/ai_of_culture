/// <reference types="vite/client" />

export type PlaceType = 'monument' | 'temple' | 'pagoda' | 'festival'
export type SessionMode = 'onsite' | 'remote'
export type GuidanceState = 'active' | 'paused' | 'stopped'
export type PreferenceTopic = 'history' | 'architecture'
export type PreferenceDepth = 'summary' | 'detail'
export type ScheduleStatus = 'confirmed' | 'postponed' | 'unconfirmed'

export interface GeoPoint {
  lat: number
  lng: number
}

export interface SourceRef {
  id: string
  title: string
  url: string
  status: 'approved' | 'pending_review' | 'revoked'
}

export interface Citation {
  sourceId: string
  excerpt: string
}

export interface FestivalSchedule {
  year: number
  status: ScheduleStatus
  date: string | null
  period: string | null
}

export interface Place {
  id: string
  name: string
  type: PlaceType
  location: GeoPoint
  area?: string | null
  topics?: string[]
  description: string | null
  media: unknown[]
  reviews: unknown[]
  sources: SourceRef[]
  schedule: FestivalSchedule | null
}

export interface PlacesResponse {
  simulated: boolean
  places: Place[]
}

export interface PlaceDetailResponse {
  simulated: boolean
  place: Place
}

export interface TourSession {
  id: string
  placeId: string
  mode: SessionMode
  state: GuidanceState
  currentStopId: string
  visited: string[]
  preferredTopic: PreferenceTopic
  preferredDepth: PreferenceDepth
  dismissedPrompts: string[]
  tripVersion: number
}

export interface SessionResponse {
  simulated: boolean
  session: TourSession
}

export interface AgentAnswer {
  status: 'answered' | 'insufficient_evidence' | 'clarification_needed'
  text: string
  citations: Citation[]
}

export interface ChatResponse {
  simulated: boolean
  sessionId: string
  currentStopId: string
  answer: AgentAnswer
}

export interface ItineraryPreviewResponse {
  simulated: boolean
  steps: string[]
  walkMinutes: number
  visitMinutes: number
  totalMinutes: number
  deltaMinutes?: number | null
  warnings: string[]
}

export interface ApiErrorBody {
  error: {
    code: string
    message: string
    traceId?: string
  }
}
