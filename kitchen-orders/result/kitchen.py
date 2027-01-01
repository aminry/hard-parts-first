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
    if not order:
        return []

    total_steps = sum(len(dish.steps) for dish in order)
    next_step = [0] * len(order)
    dish_free = [0] * len(order)
    dish_remaining = [sum(MINUTES[s] for s in dish.steps) for dish in order]
    station_free = {station: 0 for station in MINUTES}
    station_remaining = {station: 0 for station in MINUTES}
    for dish in order:
        for station in dish.steps:
            station_remaining[station] += MINUTES[station]

    best_end: int | None = None
    best_plan: list[Block] = []
    plan: list[Block] = []

    def lower_bound() -> int:
        dish_bound = 0
        earliest_on: dict[str, int] = {}

        for i, dish in enumerate(order):
            dish_bound = max(dish_bound, dish_free[i] + dish_remaining[i])
            elapsed = dish_free[i]
            for station in dish.steps[next_step[i]:]:
                if station not in earliest_on or elapsed < earliest_on[station]:
                    earliest_on[station] = elapsed
                elapsed += MINUTES[station]

        station_bound = max(
            (
                max(station_free[s], earliest_on[s]) + station_remaining[s]
                for s in MINUTES
                if station_remaining[s] > 0
            ),
            default=0,
        )
        return max(dish_bound, station_bound)

    def search() -> None:
        nonlocal best_end, best_plan

        if best_end is not None and lower_bound() >= best_end:
            return

        if len(plan) == total_steps:
            end = max((block.end for block in plan), default=0)
            if best_end is None or end < best_end:
                best_end = end
                best_plan = list(plan)
            return

        seen_states: set[tuple[tuple[str, ...], int]] = set()
        for dish_idx, dish in enumerate(order):
            step_idx = next_step[dish_idx]
            if step_idx >= len(dish.steps):
                continue

            state = (dish.steps[step_idx:], dish_free[dish_idx])
            if state in seen_states:
                continue
            seen_states.add(state)

            station = dish.steps[step_idx]
            duration = MINUTES[station]
            start = max(dish_free[dish_idx], station_free[station])
            end = start + duration

            old_dish_free = dish_free[dish_idx]
            old_station_free = station_free[station]

            next_step[dish_idx] = step_idx + 1
            dish_free[dish_idx] = end
            dish_remaining[dish_idx] -= duration
            station_free[station] = end
            station_remaining[station] -= duration
            plan.append(Block(dish_idx, station, start, end))

            search()

            plan.pop()
            next_step[dish_idx] = step_idx
            dish_free[dish_idx] = old_dish_free
            dish_remaining[dish_idx] += duration
            station_free[station] = old_station_free
            station_remaining[station] += duration

    search()
    return best_plan
