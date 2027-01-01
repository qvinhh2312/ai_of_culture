import type { GeoPoint } from '../types/contracts'

const EARTH_RADIUS_KM = 6371

/**
 * Tính khoảng cách Haversine (km) ngay trên thiết bị khách (M2 / G1).
 * Tọa độ GPS của khách tuyệt đối không gửi lên server.
 */
export function distanceKm(from: GeoPoint, to: GeoPoint): number {
  const toRad = (deg: number) => (deg * Math.PI) / 180
  const dLat = toRad(to.lat - from.lat)
  const dLng = toRad(to.lng - from.lng)
  const a =
    Math.sin(dLat / 2) ** 2 +
    Math.cos(toRad(from.lat)) * Math.cos(toRad(to.lat)) * Math.sin(dLng / 2) ** 2
  return 2 * EARTH_RADIUS_KM * Math.asin(Math.sqrt(a))
}
