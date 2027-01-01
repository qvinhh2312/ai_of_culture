import { useEffect, useRef } from 'react'
import L from 'leaflet'
import type { Place } from '../../types/contracts'

const HUE_CENTER: [number, number] = [16.4698, 107.5784]
const DEFAULT_ZOOM = 13
const TILE_URL =
  (import.meta.env.VITE_MAP_TILE_URL as string | undefined) ??
  'https://tile.openstreetmap.org/{z}/{x}/{y}.png'

interface HueMapProps {
  places: Place[]
  selectedId: string | null
  onSelectPlace: (placeId: string) => void
}

/**
 * Bản đồ OpenStreetMap tâm Huế (chủ sở hữu: Sơn — M1, G1).
 * - Không tự động xin quyền GPS khi mở trang.
 * - Giữ nguyên mức zoom và tâm bản đồ khi mở/đóng chi tiết địa điểm.
 * - TODO (P2): gom cụm marker và tách chọn ID khi hai hồ sơ trùng tọa độ (D06 / H02).
 */
export function HueMap({ places, selectedId, onSelectPlace }: HueMapProps) {
  const containerRef = useRef<HTMLDivElement | null>(null)
  const mapRef = useRef<L.Map | null>(null)
  const markersRef = useRef<L.LayerGroup | null>(null)

  useEffect(() => {
    if (!containerRef.current || mapRef.current) return
    const map = L.map(containerRef.current, {
      center: HUE_CENTER,
      zoom: DEFAULT_ZOOM,
    })
    L.tileLayer(TILE_URL, {
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
      maxZoom: 19,
    }).addTo(map)
    markersRef.current = L.layerGroup().addTo(map)
    mapRef.current = map

    // Kéo bảng thông tin làm đổi kích thước khung bản đồ; Leaflet chỉ tự theo dõi cửa sổ.
    const resizeObserver = new ResizeObserver(() => map.invalidateSize({ animate: false }))
    resizeObserver.observe(containerRef.current)

    return () => {
      resizeObserver.disconnect()
      map.remove()
      mapRef.current = null
      markersRef.current = null
    }
  }, [])

  useEffect(() => {
    const group = markersRef.current
    if (!group) return
    group.clearLayers()

    for (const place of places) {
      const isSelected = place.id === selectedId
      const marker = L.circleMarker([place.location.lat, place.location.lng], {
        radius: isSelected ? 10 : 7,
        color: isSelected ? '#08786d' : '#143751',
        fillColor: isSelected ? '#08786d' : '#397abd',
        fillOpacity: 0.85,
        weight: 2,
      })
      marker.bindTooltip(`${place.id} · ${place.name}`)
      marker.on('click', () => onSelectPlace(place.id))
      marker.addTo(group)
    }
  }, [places, selectedId, onSelectPlace])

  return <div ref={containerRef} className="map-container" aria-label="Bản đồ di tích Huế" />
}
