import type { Place } from '../../types/contracts'

interface PlaceDetailPanelProps {
  place: Place
  onClose: () => void
  onStartRemoteTour: (placeId: string) => void
}

/**
 * Màn chi tiết hồ sơ địa điểm & lễ hội (chủ sở hữu: Tú + Công + Cao — M3, M4).
 */
export function PlaceDetailPanel({ place, onClose, onStartRemoteTour }: PlaceDetailPanelProps) {
  return (
    <section aria-label={`Chi tiết ${place.name}`}>
      <div className="row" style={{ justifyContent: 'space-between' }}>
        <h2 style={{ margin: '4px 0', fontSize: 18 }}>
          {place.id} · {place.name}
        </h2>
        <button type="button" className="btn" onClick={onClose}>
          Đóng
        </button>
      </div>
      <p className="muted" style={{ marginTop: 4 }}>
        Loại: {place.type === 'festival' ? 'Lễ hội' : 'Di tích'}
      </p>

      {place.media.length === 0 ? (
        <p className="muted">Ảnh: Chưa có ảnh được cấp quyền sử dụng.</p>
      ) : null}

      <p>{place.description ?? 'Mô tả: Chưa có dữ liệu đã kiểm chứng.'}</p>

      {place.schedule ? (
        <p>
          <strong>Lịch năm {place.schedule.year}:</strong>{' '}
          {place.schedule.status === 'unconfirmed'
            ? 'Chưa công bố lịch 2027'
            : (place.schedule.date ?? place.schedule.period ?? 'Đã cập nhật')}
        </p>
      ) : null}

      <p className="muted">
        Nguồn: {place.sources.length === 0 ? 'Chưa gắn nguồn duyệt.' : `${place.sources.length} nguồn`}
      </p>
      <p className="muted">
        Nhận xét đã duyệt: {place.reviews.length === 0 ? 'Chưa có nhận xét.' : `${place.reviews.length} nhận xét`}
      </p>

      {place.id === 'D01' ? (
        <button type="button" className="btn btn-primary" onClick={() => onStartRemoteTour(place.id)}>
          Bắt đầu hướng dẫn từ xa ({place.id})
        </button>
      ) : null}
    </section>
  )
}
