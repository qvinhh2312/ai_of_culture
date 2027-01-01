import type {
  ApiErrorBody,
  ChatResponse,
  GuidanceState,
  ItineraryPreviewResponse,
  PlaceDetailResponse,
  PlaceType,
  PlacesResponse,
  PreferenceDepth,
  PreferenceTopic,
  SessionMode,
  SessionResponse,
} from '../types/contracts'

const API_BASE = (import.meta.env.VITE_API_BASE_URL as string | undefined) ?? '/api/v1'

export class ApiClientError extends Error {
  readonly status: number
  readonly code: string

  constructor(status: number, code: string, message: string) {
    super(message)
    this.status = status
    this.code = code
  }
}

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    ...init,
    headers: {
      'Content-Type': 'application/json',
      ...(init?.headers ?? {}),
    },
  })
  if (!res.ok) {
    let body: ApiErrorBody | null = null
    try {
      body = (await res.json()) as ApiErrorBody
    } catch {
      body = null
    }
    throw new ApiClientError(
      res.status,
      body?.error?.code ?? 'REQUEST_FAILED',
      body?.error?.message ?? `Yêu cầu thất bại (HTTP ${res.status}).`,
    )
  }
  return (await res.json()) as T
}

export const apiClient = {
  getPlaces: (signal?: AbortSignal) => request<PlacesResponse>('/places', { signal }),

  getPlace: (id: string, signal?: AbortSignal) =>
    request<PlaceDetailResponse>(`/places/${encodeURIComponent(id)}`, { signal }),

  searchPlaces: (
    params: { q?: string; type?: PlaceType | ''; area?: string; topic?: string },
    signal?: AbortSignal,
  ) => {
    const qs = new URLSearchParams()
    if (params.q) qs.set('q', params.q)
    if (params.type) qs.set('type', params.type)
    if (params.area) qs.set('area', params.area)
    if (params.topic) qs.set('topic', params.topic)
    const suffix = qs.toString() ? `?${qs.toString()}` : ''
    return request<PlacesResponse>(`/search${suffix}`, { signal })
  },

  createSession: (
    body: {
      placeId: string
      mode: SessionMode
      preferredTopic?: PreferenceTopic
      preferredDepth?: PreferenceDepth
    },
    signal?: AbortSignal,
  ) =>
    request<SessionResponse>('/sessions', {
      method: 'POST',
      body: JSON.stringify(body),
      signal,
    }),

  updateSession: (
    sessionId: string,
    patch: {
      state?: GuidanceState
      currentStopId?: string
      preferredTopic?: PreferenceTopic
      preferredDepth?: PreferenceDepth
      dismissedPromptId?: string
    },
    signal?: AbortSignal,
  ) =>
    request<SessionResponse>(`/sessions/${encodeURIComponent(sessionId)}`, {
      method: 'PATCH',
      body: JSON.stringify(patch),
      signal,
    }),

  askAgent: (sessionId: string, question: string, signal?: AbortSignal) =>
    request<ChatResponse>('/chat', {
      method: 'POST',
      body: JSON.stringify({ sessionId, question }),
      signal,
    }),

  previewItinerary: (sessionId: string, minutes: number, signal?: AbortSignal) =>
    request<ItineraryPreviewResponse>('/itineraries/preview', {
      method: 'POST',
      body: JSON.stringify({ sessionId, minutes }),
      signal,
    }),
}
