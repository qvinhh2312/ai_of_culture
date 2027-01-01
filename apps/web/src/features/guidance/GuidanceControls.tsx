import type { GuidanceState } from '../../types/contracts'

interface GuidanceControlsProps {
  state: GuidanceState
  onChangeState: (next: GuidanceState) => void
}

/**
 * Bộ điều khiển Bật / Tạm dừng / Tắt hướng dẫn (chủ sở hữu: Sơn + Tú — G4).
 * Quy tắc:
 * - Tạm dừng giữ nguyên bước hiện tại.
 * - Tắt hủy luôn mọi lời mời/yêu cầu gợi ý đang tải (AbortController).
 */
export function GuidanceControls({ state, onChangeState }: GuidanceControlsProps) {
  return (
    <div className="row" role="group" aria-label="Điều khiển hướng dẫn G4">
      <span className="muted">Hướng dẫn:</span>
      <button
        type="button"
        className={`btn ${state === 'active' ? 'btn-primary' : ''}`}
        onClick={() => onChangeState('active')}
      >
        Bật
      </button>
      <button
        type="button"
        className={`btn ${state === 'paused' ? 'btn-primary' : ''}`}
        onClick={() => onChangeState('paused')}
      >
        Tạm dừng
      </button>
      <button
        type="button"
        className={`btn ${state === 'stopped' ? 'btn-primary' : ''}`}
        onClick={() => onChangeState('stopped')}
      >
        Tắt
      </button>
    </div>
  )
}
