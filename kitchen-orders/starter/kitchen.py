from dataclasses import dataclass

MINUTES = {"prep": 2, "board": 3, "grill": 4}


@dataclass(frozen=True)
class Dish:
    name: str
    steps: tuple[str, ...]


@dataclass(frozen=True)
class Block:
    dish: int  # index into order
    station: str
    start: int
    end: int


KEBAB = Dish("kebab", ("prep", "board", "grill"))
STEAK = Dish("steak", ("prep", "grill", "board"))


def schedule(order: list[Dish]) -> list[Block]:
    """Return a plan where the last step ends as early as possible."""
    raise NotImplementedError
