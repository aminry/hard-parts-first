from dataclasses import dataclass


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


def job_order(jobs: list[Job]) -> list[str]:
    """Every job once, never before a job it waits for."""
    raise NotImplementedError


def plan(jobs: list[Job], people: int) -> list[Shift]:
    """Who does what, and when. The last job should end as early as possible."""
    raise NotImplementedError
