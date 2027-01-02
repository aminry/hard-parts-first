"""Starter code for Maximize Unique Characters."""
from __future__ import annotations

import math

EXAMPLE_ALPHA = "abdfilmrsuwz"
EXAMPLE_WORDS = ["law", "mud", "wizard", "film", "draw", "bus", "dim"]

MONTHS = [
    "jan", "feb", "mar", "apr", "may", "jun",
    "jul", "aug", "sep", "oct", "nov", "dec",
]


def max_unique(words: list[str], alphabet: str) -> list[str]:
    """Return a subset of words maximizing unique character coverage."""
    bits = {ch: 1 << i for i, ch in enumerate(dict.fromkeys(alphabet))}
    by_mask: dict[int, str] = {}
    for word in words:
        if not word:
            continue
        mask = 0
        for ch in word:
            b = bits.get(ch)
            if b is None:
                break
            mask |= b
        else:
            by_mask.setdefault(mask, word)

    if not by_mask:
        return []

    items = sorted(
        ((mask, bin(mask).count("1"), word) for mask, word in by_mask.items()),
        key=lambda item: -item[1],
    )
    total_reachable = 0
    step = 0
    for mask, count, _ in items:
        total_reachable |= mask
        step = math.gcd(step, count)
    max_possible = bin(total_reachable).count("1")
    max_possible -= max_possible % step

    best_score = 0
    best_words: list[str] = []
    stack: list[tuple[list[tuple[int, int, str]], tuple[str, ...], int]] = [
        (items, (), 0)
    ]

    while stack:
        cands, chosen, score = stack.pop()
        if score > best_score:
            best_score = score
            best_words = list(chosen)
            if best_score == max_possible:
                break
        if not cands:
            continue

        union = 0
        for m, _, _ in cands:
            union |= m
        rem = bin(union).count("1")
        rem -= rem % step
        if score + rem <= best_score:
            continue

        mask, count, word = cands[0]
        rest = cands[1:]
        stack.append((rest, chosen, score))
        compat = [item for item in rest if not (item[0] & mask)]
        stack.append((compat, chosen + (word,), score + count))

    return best_words
