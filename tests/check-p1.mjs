import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'

const sample = JSON.parse(readFileSync(new URL('./fixtures/p1.json', import.meta.url), 'utf8'))
const { places, session, route, answer } = sample
assert.equal(sample.simulated, true)
assert.deepEqual(places.map(p => p.id).sort(), ['D01', 'D02', 'H01'])
for (const { location: { lat, lng } } of places) {
  assert.ok(Number.isFinite(lat) && Math.abs(lat) <= 90)
  assert.ok(Number.isFinite(lng) && Math.abs(lng) <= 180)
}
const festival = places.find(p => p.id === 'H01')
assert.equal(festival.schedule.status, 'unconfirmed')
assert.equal(festival.schedule.date, null)
assert.equal(answer.status, 'insufficient_evidence')
assert.deepEqual(answer.citations, [])
assert.equal(session.placeId, 'D01')
assert.equal(route.placeId, session.placeId)
const stops = new Map(route.stops.map(s => [s.id, s.visitMinutes]))
assert.equal(stops.size, route.stops.length)
for (const id of [...session.visited, session.currentStopId, 'EXIT']) assert.ok(stops.has(id))
for (const edge of route.edges) {
  assert.ok(stops.has(edge.from) && stops.has(edge.to))
  assert.ok(Number.isFinite(edge.minutes) && edge.minutes > 0)
}
const walk = (from, to) => route.edges.find(e => e.from === from && e.to === to).minutes
const direct = walk('S1', 'EXIT')
const via = walk('S1', 'S2') + walk('S2', 'EXIT')
assert.equal(direct, 8)
assert.equal(via, 14)
assert.equal(via + stops.get('S2') - direct, 16)
console.log('P1 OK — D01, D02, H01 và tuyến mô phỏng 8/24 phút')
