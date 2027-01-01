from __future__ import annotations

import heapq
from itertools import count

from network import Network, Ride

CHANGE = 5  # minutes, every time you switch lines. Getting on the first train is free.


def total_minutes(route: list[Ride]) -> int:
    return sum(ride.minutes for ride in route) + CHANGE * count_changes(route)


def count_changes(route: list[Ride]) -> int:
    return sum(a.line != b.line for a, b in zip(route, route[1:]))


def _search(network: Network, start: str, end: str, max_changes: int | None) -> list[Ride] | None:
    if start == end:
        return []

    seq = count()
    start_state = (start, None) if max_changes is None else (start, None, 0)
    best = {start_state: 0}
    min_changes: dict[tuple, int] = {}
    prev: dict[tuple, tuple[tuple, Ride]] = {}
    heap = [(0, 0, next(seq), start_state)]

    while heap:
        minutes, changes, _, state = heapq.heappop(heap)
        if minutes > best[state]:
            continue

        station, line = state[0], state[1]
        if max_changes is not None:
            node = (station, line)
            if node in min_changes and changes >= min_changes[node]:
                continue
            min_changes[node] = changes

        if station == end:
            route = []
            while state in prev:
                state, ride = prev[state]
                route.append(ride)
            route.reverse()
            return route

        for ride in network.rides_from(station):
            switched = line is not None and ride.line != line
            next_changes = changes + switched
            if max_changes is not None:
                if next_changes > max_changes:
                    continue
                next_node = (ride.end, ride.line)
                if next_node in min_changes and next_changes >= min_changes[next_node]:
                    continue

            next_minutes = minutes + ride.minutes + (CHANGE if switched else 0)
            next_state = (ride.end, ride.line) if max_changes is None else (ride.end, ride.line, next_changes)
            if next_state not in best or next_minutes < best[next_state]:
                best[next_state] = next_minutes
                prev[next_state] = (state, ride)
                heapq.heappush(heap, (next_minutes, next_changes, next(seq), next_state))

    return None


def fastest(network: Network, start: str, end: str) -> list[Ride] | None:
    """The route with the fewest total minutes. [] if start is end, None if there's no way."""
    return _search(network, start, end, None)


def fastest_with_limit(network: Network, start: str, end: str, max_changes: int) -> list[Ride] | None:
    """The same, but you may switch lines at most max_changes times."""
    return _search(network, start, end, max_changes)
