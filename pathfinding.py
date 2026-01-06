from __future__ import annotations

import heapq
from dataclasses import dataclass
from typing import Dict, Iterable, List, Optional, Set, Tuple

Point = Tuple[int, int]


@dataclass(frozen=True)
class Grid:
    width: int
    height: int
    walls: Set[Point]

    def in_bounds(self, p: Point) -> bool:
        x, y = p
        return 0 <= x < self.width and 0 <= y < self.height

    def passable(self, p: Point) -> bool:
        return p not in self.walls

    def neighbors(self, p: Point) -> Iterable[Point]:
        x, y = p
        candidates = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
        for n in candidates:
            if self.in_bounds(n) and self.passable(n):
                yield n


def manhattan(a: Point, b: Point) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


@dataclass
class SearchResult:
    path: List[Point]
    expanded_nodes: int


class AStar:
    def __init__(self, grid: Grid):
        self.grid = grid

    def search(self, start: Point, goal: Point) -> SearchResult:
        if start == goal:
            return SearchResult([start], 0)

        open_set: List[Tuple[int, int, Point]] = []
        counter = 0
        heapq.heappush(open_set, (manhattan(start, goal), counter, start))
        g_score: Dict[Point, int] = {start: 0}
        came_from: Dict[Point, Point] = {}
        closed: Set[Point] = set()
        expanded = 0

        while open_set:
            _, _, current = heapq.heappop(open_set)
            if current in closed:
                continue
            closed.add(current)
            expanded += 1

            if current == goal:
                return SearchResult(_reconstruct(came_from, start, goal), expanded)

            for neighbor in self.grid.neighbors(current):
                tentative = g_score[current] + 1
                if tentative < g_score.get(neighbor, 1_000_000):
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative
                    counter += 1
                    f_score = tentative + manhattan(neighbor, goal)
                    heapq.heappush(open_set, (f_score, counter, neighbor))

        return SearchResult([], expanded)


class BidirectionalAStar:
    def __init__(self, grid: Grid):
        self.grid = grid

    def search(self, start: Point, goal: Point) -> SearchResult:
        if start == goal:
            return SearchResult([start], 0)

        open_fwd: List[Tuple[int, int, Point]] = []
        open_bwd: List[Tuple[int, int, Point]] = []
        counter_fwd = 0
        counter_bwd = 0
        heapq.heappush(open_fwd, (manhattan(start, goal), counter_fwd, start))
        heapq.heappush(open_bwd, (manhattan(goal, start), counter_bwd, goal))

        came_from_fwd: Dict[Point, Point] = {}
        came_from_bwd: Dict[Point, Point] = {}
        g_fwd: Dict[Point, int] = {start: 0}
        g_bwd: Dict[Point, int] = {goal: 0}
        closed_fwd: Set[Point] = set()
        closed_bwd: Set[Point] = set()

        expanded = 0
        meet: Optional[Point] = None
        forward_turn = True

        while open_fwd and open_bwd:
            if forward_turn:
                _, _, current = heapq.heappop(open_fwd)
                if current in closed_fwd:
                    forward_turn = False
                    continue
                closed_fwd.add(current)
                expanded += 1
                if current in closed_bwd:
                    meet = current
                    break
                for neighbor in self.grid.neighbors(current):
                    tentative = g_fwd[current] + 1
                    if tentative < g_fwd.get(neighbor, 1_000_000):
                        came_from_fwd[neighbor] = current
                        g_fwd[neighbor] = tentative
                        counter_fwd += 1
                        f_score = tentative + manhattan(neighbor, goal)
                        heapq.heappush(open_fwd, (f_score, counter_fwd, neighbor))
                        if neighbor in closed_bwd:
                            meet = neighbor
                            break
                if meet is not None:
                    break
            else:
                _, _, current = heapq.heappop(open_bwd)
                if current in closed_bwd:
                    forward_turn = True
                    continue
                closed_bwd.add(current)
                expanded += 1
                if current in closed_fwd:
                    meet = current
                    break
                for neighbor in self.grid.neighbors(current):
                    tentative = g_bwd[current] + 1
                    if tentative < g_bwd.get(neighbor, 1_000_000):
                        came_from_bwd[neighbor] = current
                        g_bwd[neighbor] = tentative
                        counter_bwd += 1
                        f_score = tentative + manhattan(neighbor, start)
                        heapq.heappush(open_bwd, (f_score, counter_bwd, neighbor))
                        if neighbor in closed_fwd:
                            meet = neighbor
                            break
                if meet is not None:
                    break

            forward_turn = not forward_turn

        if meet is None:
            return SearchResult([], expanded)

        path = _reconstruct_bidirectional(meet, came_from_fwd, came_from_bwd, start, goal)
        return SearchResult(path, expanded)


def _reconstruct(came_from: Dict[Point, Point], start: Point, goal: Point) -> List[Point]:
    current = goal
    path = [current]
    while current != start:
        current = came_from[current]
        path.append(current)
    path.reverse()
    return path


def _reconstruct_bidirectional(
    meet: Point,
    came_from_fwd: Dict[Point, Point],
    came_from_bwd: Dict[Point, Point],
    start: Point,
    goal: Point,
) -> List[Point]:
    path_start = _reconstruct(came_from_fwd, start, meet)
    path_goal = _reconstruct(came_from_bwd, goal, meet)
    path_goal.reverse()
    return path_start + path_goal[1:]
