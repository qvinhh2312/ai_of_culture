import type { ItineraryPreviewResponse } from '../../types/contracts'

interface ItineraryPanelProps {
  preview: ItineraryPreviewResponse | null
  loading: boolean
  error: string | null
  onPreview: (minutes: number) => void
}

/**
 * Hiển thị lịch trình nội khu D01 tách phút đi, phút xem và lối ra (chủ sở hữu: Hải + Thư — L1, G2, L3).
 */
export function ItineraryPanel({ preview, loading, error, onPreview }: ItineraryPanelProps) {
  return (
    <section aria-label="Lộ trình nội khu Đại Nội">
      <div className="row" style={{ marginBottom: 8 }}>
        <button type="button" className="btn" disabled={loading} onClick={() => onPreview(30)}>
          Tuyến 30 phút
        </button>
        <button type="button" className="btn" disabled={loading} onClick={() => onPreview(60)}>
          Tuyến 60 phút
        </button>
        <button type="button" className="btn" disabled={loading} onClick={() => onPreview(10)}>
          Rút còn 10 phút
        </button>
      </div>
      {error ? <p className="muted">{error}</p> : null}
      {preview ? (
        <div className="muted">
          <div>Bước: {preview.steps.join(' → ')}</div>
          <div>
            Đi bộ: {preview.walkMinutes} phút · Xem: {preview.visitMinutes} phút · Tổng:{' '}
            {preview.totalMinutes} phút
          </div>
        </div>
      ) : null}
    </section>
  )
}
