import { useCallback, useEffect, useRef, useState } from 'react'
import { ChatPanel } from './features/agent/ChatPanel'
import { GuidanceControls } from './features/guidance/GuidanceControls'
import { ItineraryPanel } from './features/itinerary/ItineraryPanel'
import { BottomSheet } from './features/map/BottomSheet'
import type { SheetSnap } from './features/map/BottomSheet'
import { HueMap } from './features/map/HueMap'
import { PlaceDetailPanel } from './features/places/PlaceDetailPanel'
import { apiClient, ApiClientError } from './lib/apiClient'
import type {
  AgentAnswer,
  GuidanceState,
  ItineraryPreviewResponse,
  Place,
  PreferenceDepth,
  PreferenceTopic,
  TourSession,
} from './types/contracts'

export function App() {
  const [places, setPlaces] = useState<Place[]>([])
  const [simulated, setSimulated] = useState(true)
  const [selectedId, setSelectedId] = useState<string | null>(null)
  const [sheetSnap, setSheetSnap] = useState<SheetSnap>('half')
  const [query, setQuery] = useState('')
  const [loadingPlaces, setLoadingPlaces] = useState(false)
  const [placesError, setPlacesError] = useState<string | null>(null)

  const [session, setSession] = useState<TourSession | null>(null)
  const [answer, setAnswer] = useState<AgentAnswer | null>(null)
  const [chatLoading, setChatLoading] = useState(false)
  const [chatError, setChatError] = useState<string | null>(null)
  const [itinerary, setItinerary] = useState<ItineraryPreviewResponse | null>(null)
  const [itineraryLoading, setItineraryLoading] = useState(false)
  const [itineraryError, setItineraryError] = useState<string | null>(null)

  // AbortController cho G4: khi tắt hướng dẫn sẽ hủy ngay yêu cầu đang tải.
  const activeRequestRef = useRef<AbortController | null>(null)

  const loadPlaces = useCallback(async (searchQuery: string) => {
    setLoadingPlaces(true)
    setPlacesError(null)
    try {
      const res = searchQuery.trim()
        ? await apiClient.searchPlaces({ q: searchQuery.trim() })
        : await apiClient.getPlaces()
      setSimulated(res.simulated)
      setPlaces(res.places)
    } catch (err) {
      setPlacesError(err instanceof Error ? err.message : 'Không tải được danh sách địa điểm.')
    } finally {
      setLoadingPlaces(false)
    }
  }, [])

  useEffect(() => {
    void loadPlaces('')
  }, [loadPlaces])

  const selectedPlace = places.find((p) => p.id === selectedId) ?? null

  const handleSelectPlace = useCallback((placeId: string) => {
    setSelectedId(placeId)
    // Chạm marker khi bảng đang thu gọn thì mở bảng để thấy chi tiết.
    setSheetSnap((current) => (current === 'collapsed' ? 'half' : current))
  }, [])

  const handleStartRemoteTour = async (placeId: string) => {
    try {
      const res = await apiClient.createSession({ placeId, mode: 'remote' })
      setSession(res.session)
      setAnswer(null)
      setItinerary(null)
      setChatError(null)
      setItineraryError(null)
    } catch (err) {
      setChatError(err instanceof Error ? err.message : 'Không tạo được phiên tham quan.')
    }
  }

  const handleGuidanceState = async (next: GuidanceState) => {
    if (next === 'stopped') {
      activeRequestRef.current?.abort()
      activeRequestRef.current = null
      setChatLoading(false)
      setItineraryLoading(false)
    }
    if (!session) return
    try {
      const res = await apiClient.updateSession(session.id, { state: next })
      setSession(res.session)
    } catch (err) {
      setChatError(err instanceof Error ? err.message : 'Không cập nhật được trạng thái.')
    }
  }

  const handlePreference = async (topic: PreferenceTopic, depth: PreferenceDepth) => {
    if (!session) return
    try {
      const res = await apiClient.updateSession(session.id, {
        preferredTopic: topic,
        preferredDepth: depth,
      })
      setSession(res.session)
    } catch (err) {
      setChatError(err instanceof Error ? err.message : 'Không cập nhật được tùy chọn.')
    }
  }

  const handleAsk = async (question: string) => {
    if (!session || session.state === 'stopped') return
    activeRequestRef.current?.abort()
    const controller = new AbortController()
    activeRequestRef.current = controller
    setChatLoading(true)
    setChatError(null)
    try {
      const res = await apiClient.askAgent(session.id, question, controller.signal)
      setAnswer(res.answer)
    } catch (err) {
      if ((err as Error).name !== 'AbortError') {
        setChatError(err instanceof Error ? err.message : 'Lỗi khi hỏi trợ lý.')
      }
    } finally {
      if (activeRequestRef.current === controller) {
        activeRequestRef.current = null
        setChatLoading(false)
      }
    }
  }

  const handlePreviewItinerary = async (minutes: number) => {
    if (!session) return
    setItineraryLoading(true)
    setItineraryError(null)
    try {
      const res = await apiClient.previewItinerary(session.id, minutes)
      setItinerary(res)
    } catch (err) {
      if (err instanceof ApiClientError) {
        setItineraryError(err.message)
      } else {
        setItineraryError('Không tính được lộ trình.')
      }
    } finally {
      setItineraryLoading(false)
    }
  }

  return (
    <div className="app-shell">
      <header className="topbar">
        <strong>Văn Du Huế</strong>
        <div className="row">
          {simulated ? <span className="badge-sim">Mô phỏng</span> : null}
          <button
            type="button"
            className="btn"
            onClick={() =>
              alert('GPS chỉ được xin quyền sau khi người dùng chủ động bật định vị (G1).')
            }
          >
            Vị trí của tôi
          </button>
        </div>
      </header>

      <main className="workspace">
        <HueMap places={places} selectedId={selectedId} onSelectPlace={handleSelectPlace} />

        <BottomSheet snap={sheetSnap} onSnapChange={setSheetSnap} contentKey={selectedId}>
          <div className="row" style={{ marginBottom: 10 }}>
            <input
              className="input"
              type="search"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Tìm không dấu (vd: thien mu)"
              aria-label="Tìm địa điểm"
            />
            <button type="button" className="btn btn-primary" onClick={() => void loadPlaces(query)}>
              Tìm
            </button>
            <button
              type="button"
              className="btn"
              onClick={() => {
                setQuery('')
                void loadPlaces('')
              }}
            >
              Xóa lọc
            </button>
          </div>

          {placesError ? <p className="muted">Lỗi kết nối: {placesError}</p> : null}
          {loadingPlaces ? <p className="muted">Đang tải địa điểm...</p> : null}

          {!loadingPlaces && !placesError && places.length === 0 ? (
            <p className="muted">Không có địa điểm phù hợp. Hãy thử xóa lọc.</p>
          ) : null}

          {selectedPlace ? (
            <PlaceDetailPanel
              place={selectedPlace}
              onClose={() => setSelectedId(null)}
              onStartRemoteTour={(id) => void handleStartRemoteTour(id)}
            />
          ) : (
            <div>
              {places.map((place) => (
                <button
                  key={place.id}
                  type="button"
                  className={`place-item ${selectedId === place.id ? 'selected' : ''}`}
                  onClick={() => handleSelectPlace(place.id)}
                >
                  <strong>
                    {place.id} · {place.name}
                  </strong>
                  <div className="muted">{place.type === 'festival' ? 'Lễ hội' : 'Di tích'}</div>
                </button>
              ))}
            </div>
          )}

          {session ? (
            <div style={{ marginTop: 14, paddingTop: 12, borderTop: '1px solid var(--border)' }}>
              <GuidanceControls
                state={session.state}
                onChangeState={(next) => void handleGuidanceState(next)}
              />
              <p className="muted" style={{ margin: '6px 0' }}>
                Phiên: {session.id} · Điểm hiện tại: {session.currentStopId} · Trạng thái:{' '}
                {session.state}
              </p>
              <ItineraryPanel
                preview={itinerary}
                loading={itineraryLoading}
                error={itineraryError}
                onPreview={(minutes) => void handlePreviewItinerary(minutes)}
              />
              <div style={{ marginTop: 10 }}>
                <ChatPanel
                  topic={session.preferredTopic}
                  depth={session.preferredDepth}
                  answer={answer}
                  loading={chatLoading}
                  error={chatError}
                  onChangePreference={(t, d) => void handlePreference(t, d)}
                  onAsk={(q) => void handleAsk(q)}
                />
              </div>
            </div>
          ) : null}
        </BottomSheet>
      </main>
    </div>
  )
}
