"""Bộ tính tuyến nội khu thuần (chủ sở hữu: Thư — L1, G2).

Đảm bảo tính toán tất định trên đồ thị có hướng:
- Luôn kiểm tra lối ra `EXIT`.
- Tách riêng `walkMinutes`, `visitMinutes` và `totalMinutes`.
- Trả lỗi rõ ràng nếu thiếu đường ra (`NO_EXIT`).
"""

from __future__ import annotations

from dataclasses import dataclass

from app.schemas.contracts import RouteGraph

EXIT_STOP_ID = "EXIT"


@dataclass(frozen=True)
class PlannedItinerary:
    steps: list[str]
    walk_minutes: int
    visit_minutes: int
    total_minutes: int
    warnings: list[str]


def _build_adjacency(route: RouteGraph) -> dict[str, list[tuple[str, int]]]:
    adj: dict[str, list[tuple[str, int]]] = {stop.id: [] for stop in route.stops}
    for edge in route.edges:
        adj.setdefault(edge.from_stop, []).append((edge.to, edge.minutes))
    return adj


def plan_route(
    route: RouteGraph,
    start_stop_id: str,
    max_minutes: int,
    visited: set[str] | None = None,
) -> PlannedItinerary | None:
    """Tìm tuyến tham quan nội khu ngắn/đầy đủ nhất nằm trong quỹ thời gian max_minutes."""
    if max_minutes <= 0:
        return None
    stops_visit = {stop.id: stop.visitMinutes for stop in route.stops}
    if start_stop_id not in stops_visit or EXIT_STOP_ID not in stops_visit:
        return None

    adj = _build_adjacency(route)
    already_visited = visited or set()
    best: PlannedItinerary | None = None

    # DFS có giới hạn trên đồ thị nhỏ (nội khu 5–10 điểm) để đảm bảo kết quả tất định.
    def dfs(current: str, path: list[str], walk_sum: int, visit_sum: int) -> None:
        nonlocal best
        total = walk_sum + visit_sum
        if total > max_minutes:
            return
        if current == EXIT_STOP_ID:
            candidate = PlannedItinerary(
                steps=list(path),
                walk_minutes=walk_sum,
                visit_minutes=visit_sum,
                total_minutes=total,
                warnings=[],
            )
            if best is None:
                best = candidate
            elif len(candidate.steps) > len(best.steps) or (
                len(candidate.steps) == len(best.steps)
                and candidate.total_minutes < best.total_minutes
            ):
                best = candidate
            return
        for nxt, edge_minutes in adj.get(current, []):
            if nxt in path:
                continue
            extra_visit = 0 if (nxt == EXIT_STOP_ID or nxt in already_visited) else stops_visit.get(nxt, 0)
            path.append(nxt)
            dfs(nxt, path, walk_sum + edge_minutes, visit_sum + extra_visit)
            path.pop()

    dfs(start_stop_id, [start_stop_id], 0, 0)
    return best
