from collections import deque
from dataclasses import dataclass
import heapq


@dataclass(frozen=True)
class Job:
    name: str
    hours: int
    waits_for: tuple[str, ...] = ()


@dataclass(frozen=True)
class Shift:
    job: str
    person: int  # 0, 1, ...
    start: int
    end: int


def _build_graph(jobs: list[Job]) -> tuple[dict[str, Job], dict[str, list[str]], dict[str, int]]:
    by_name = {j.name: j for j in jobs}
    dependents: dict[str, list[str]] = {j.name: [] for j in jobs}
    indegree: dict[str, int] = {j.name: len(j.waits_for) for j in jobs}
    for j in jobs:
        for dep in j.waits_for:
            dependents[dep].append(j.name)
    return by_name, dependents, indegree


def _topo_order(dependents: dict[str, list[str]], indegree: dict[str, int]) -> list[str]:
    remaining = dict(indegree)
    ready = deque(name for name, deg in remaining.items() if deg == 0)
    order: list[str] = []

    while ready:
        name = ready.popleft()
        order.append(name)
        for nxt in dependents[name]:
            remaining[nxt] -= 1
            if remaining[nxt] == 0:
                ready.append(nxt)

    if len(order) != len(indegree):
        raise ValueError("Jobs contain a dependency cycle")
    return order


def job_order(jobs: list[Job]) -> list[str]:
    """Every job once, never before a job it waits for."""
    _, dependents, indegree = _build_graph(jobs)
    return _topo_order(dependents, indegree)


def plan(jobs: list[Job], people: int) -> list[Shift]:
    """Who does what, and when. The last job should end as early as possible."""
    if people < 1:
        raise ValueError("people must be at least 1")
    if not jobs:
        return []

    by_name, dependents, remaining = _build_graph(jobs)
    order = _topo_order(dependents, remaining)

    # Longest remaining path (including self) as priority.
    tail: dict[str, int] = {}
    for name in reversed(order):
        tail[name] = by_name[name].hours + max((tail[nxt] for nxt in dependents[name]), default=0)

    ready: list[tuple[int, str]] = []
    for name, deg in remaining.items():
        if deg == 0:
            heapq.heappush(ready, (-tail[name], name))

    free_people: list[int] = list(range(min(people, len(jobs))))
    heapq.heapify(free_people)
    in_flight: list[tuple[int, int, str]] = []  # (end_time, person, job_name)
    shifts: list[Shift] = []
    time = 0

    while len(shifts) < len(jobs):
        while free_people and ready:
            person = heapq.heappop(free_people)
            _, name = heapq.heappop(ready)
            end = time + by_name[name].hours
            shifts.append(Shift(job=name, person=person, start=time, end=end))
            heapq.heappush(in_flight, (end, person, name))

        if not in_flight:
            break

        time = in_flight[0][0]
        while in_flight and in_flight[0][0] == time:
            _, person, finished = heapq.heappop(in_flight)
            heapq.heappush(free_people, person)
            for nxt in dependents[finished]:
                remaining[nxt] -= 1
                if remaining[nxt] == 0:
                    heapq.heappush(ready, (-tail[nxt], nxt))

    return shifts
