from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass


@dataclass(frozen=True)
class Ride:
    start: str
    end: str
    minutes: int
    line: str


class Network:
    def __init__(self):
        self._rides = defaultdict(list)

    def add(self, start, end, minutes, line, one_way=False):
        self._rides[start].append(Ride(start, end, minutes, line))
        if not one_way:
            self._rides[end].append(Ride(end, start, minutes, line))

    def rides_from(self, station) -> list[Ride]:
        return list(self._rides[station])
