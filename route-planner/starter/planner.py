from __future__ import annotations

from network import Network, Ride

CHANGE = 5  # minutes, every time you switch lines. Getting on the first train is free.


def total_minutes(route: list[Ride]) -> int:
    return sum(ride.minutes for ride in route) + CHANGE * count_changes(route)


def count_changes(route: list[Ride]) -> int:
    return sum(a.line != b.line for a, b in zip(route, route[1:]))


def fastest(network: Network, start: str, end: str) -> list[Ride] | None:
    """The route with the fewest total minutes. [] if start is end, None if there's no way."""
    raise NotImplementedError


def fastest_with_limit(network: Network, start: str, end: str, max_changes: int) -> list[Ride] | None:
    """The same, but you may switch lines at most max_changes times."""
    raise NotImplementedError
