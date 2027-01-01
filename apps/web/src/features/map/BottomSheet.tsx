import { useEffect, useRef, useState } from 'react'
import type { CSSProperties, PointerEvent, ReactNode } from 'react'
import './BottomSheet.css'

export type SheetSnap = 'collapsed' | 'half' | 'full'

const SNAP_ORDER: SheetSnap[] = ['collapsed', 'half', 'full']
/** Khớp chiều cao .sheet-header (52px) cộng viền trên 1px. */
const COLLAPSED_PX = 53
/** Tỷ lệ so với vùng làm việc; mức cao nhất vẫn chừa chỗ cho bản đồ. */
const HALF_RATIO = 0.5
const FULL_RATIO = 0.8
/** Vuốt nhanh hơn ngưỡng này (px/ms) thì chuyển mức theo hướng vuốt. */
const FLING_SPEED = 0.5
/** Vuốt lố qua một mức trong khoảng này thì vẫn dừng ở mức đó. */
const OVERSHOOT_PX = 40

const SNAP_HEIGHT: Record<SheetSnap, string> = {
  collapsed: `${COLLAPSED_PX}px`,
  half: `${HALF_RATIO * 100}%`,
  full: `${FULL_RATIO * 100}%`,
}

interface DragState {
  pointerId: number
  startY: number
  startHeight: number
  height: number
  lastY: number
  lastTime: number
  /** px/ms, dương khi kéo lên. */
  speed: number
}

interface BottomSheetProps {
  snap: SheetSnap
  onSnapChange: (snap: SheetSnap) => void
  /** Đổi giá trị này thì nội dung cuộn về đầu, ví dụ khi mở hồ sơ khác. */
  contentKey: string | null
  children: ReactNode
}

/**
 * Bảng thông tin kéo được trên mobile (chủ sở hữu: Sơn — P1-06).
 * Chỉ phần đầu bảng nhận thao tác kéo, nên cuộn nội dung và cử chỉ bản đồ không bị ảnh hưởng.
 */
export function BottomSheet({ snap, onSnapChange, contentKey, children }: BottomSheetProps) {
  const sheetRef = useRef<HTMLElement | null>(null)
  const bodyRef = useRef<HTMLDivElement | null>(null)
  const dragRef = useRef<DragState | null>(null)
  const [dragHeight, setDragHeight] = useState<number | null>(null)

  useEffect(() => {
    bodyRef.current?.scrollTo({ top: 0 })
  }, [contentKey])

  const snapIndex = SNAP_ORDER.indexOf(snap)

  const moveBy = (step: number) => {
    const next = SNAP_ORDER[snapIndex + step]
    if (next) onSnapChange(next)
  }

  const snapHeights = () => {
    const available = sheetRef.current?.parentElement?.clientHeight ?? 0
    return [COLLAPSED_PX, available * HALF_RATIO, available * FULL_RATIO]
  }

  const handlePointerDown = (e: PointerEvent<HTMLDivElement>) => {
    if (dragRef.current || !sheetRef.current || e.button !== 0) return
    if ((e.target as Element).closest('button')) return
    e.currentTarget.setPointerCapture(e.pointerId)
    const height = sheetRef.current.getBoundingClientRect().height
    dragRef.current = {
      pointerId: e.pointerId,
      startY: e.clientY,
      startHeight: height,
      height,
      lastY: e.clientY,
      lastTime: e.timeStamp,
      speed: 0,
    }
    setDragHeight(height)
  }

  const handlePointerMove = (e: PointerEvent<HTMLDivElement>) => {
    const drag = dragRef.current
    if (!drag || drag.pointerId !== e.pointerId) return
    const [min, , max] = snapHeights()
    drag.height = Math.min(max, Math.max(min, drag.startHeight + drag.startY - e.clientY))
    const elapsed = e.timeStamp - drag.lastTime
    if (elapsed > 0) {
      drag.speed = (drag.lastY - e.clientY) / elapsed
      drag.lastY = e.clientY
      drag.lastTime = e.timeStamp
    }
    setDragHeight(drag.height)
  }

  const handlePointerEnd = (e: PointerEvent<HTMLDivElement>) => {
    const drag = dragRef.current
    if (!drag || drag.pointerId !== e.pointerId) return
    dragRef.current = null
    setDragHeight(null)
    // Chạm mà không kéo thì giữ nguyên mức.
    if (drag.height === drag.startHeight) return

    const heights = snapHeights()
    // Dừng tay trước khi thả thì không tính là vuốt nhanh.
    const flung =
      e.type === 'pointerup' &&
      e.timeStamp - drag.lastTime < 80 &&
      Math.abs(drag.speed) > FLING_SPEED
    const direction = Math.sign(drag.speed)
    const distances = heights.map((h) => Math.abs(h - drag.height))
    // Khi vuốt nhanh chỉ xét các mức phía trước, cộng mức vừa vượt qua (trừ mức xuất phát).
    const isCandidate = (h: number, i: number) =>
      !flung ||
      (h - drag.height) * direction > 0 ||
      (distances[i] <= OVERSHOOT_PX && Math.abs(h - drag.startHeight) > 1)
    const reachable = distances.map((d, i) => (isCandidate(heights[i], i) ? d : Infinity))
    const nearest = Math.min(...reachable)
    // Đã chạm giới hạn trên hoặc dưới thì lấy mức gần nhất.
    const target =
      nearest === Infinity
        ? distances.indexOf(Math.min(...distances))
        : reachable.indexOf(nearest)
    onSnapChange(SNAP_ORDER[target])
  }

  const dragging = dragHeight !== null
  // Chỉ CSS mobile dùng biến này; bảng cố định trên desktop không đổi chiều cao.
  const sheetStyle = {
    '--sheet-height': dragging ? `${dragHeight}px` : SNAP_HEIGHT[snap],
  } as CSSProperties
  const atBottom = snapIndex === 0
  const atTop = snapIndex === SNAP_ORDER.length - 1

  return (
    <aside
      ref={sheetRef}
      className={`sheet sheet-draggable ${dragging ? 'dragging' : ''}`}
      style={sheetStyle}
      aria-label="Bảng thông tin"
    >
      <div
        className="sheet-header"
        onPointerDown={handlePointerDown}
        onPointerMove={handlePointerMove}
        onPointerUp={handlePointerEnd}
        onPointerCancel={handlePointerEnd}
      >
        <span className="sheet-grip" aria-hidden="true" />
        <span className="sheet-title">Thông tin địa điểm</span>
        <div>
          <button
            type="button"
            className="sheet-step"
            aria-label="Thu nhỏ bảng thông tin"
            aria-controls="sheet-body"
            aria-disabled={atBottom}
            onClick={() => moveBy(-1)}
          >
            <span aria-hidden="true">▼</span>
          </button>
          <button
            type="button"
            className="sheet-step"
            aria-label="Mở rộng bảng thông tin"
            aria-controls="sheet-body"
            aria-disabled={atTop}
            onClick={() => moveBy(1)}
          >
            <span aria-hidden="true">▲</span>
          </button>
        </div>
      </div>
      <div
        ref={bodyRef}
        id="sheet-body"
        className={`sheet-body ${atBottom && !dragging ? 'collapsed' : ''}`}
      >
        {children}
      </div>
    </aside>
  )
}
