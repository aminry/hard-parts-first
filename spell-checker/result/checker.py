"""Spell checker using Symmetric Delete (SymSpell) indexing."""

from collections import defaultdict


def _deletes(word: str, max_distance: int) -> set[str]:
    """Return all strings obtained by deleting 0..max_distance chars from word."""
    result = {word}
    frontier = {word}
    for _ in range(max_distance):
        next_frontier = set()
        for item in frontier:
            if not item:
                continue
            for i in range(len(item)):
                deleted = item[:i] + item[i + 1 :]
                if deleted not in result:
                    result.add(deleted)
                    next_frontier.add(deleted)
        frontier = next_frontier
        if not frontier:
            break
    return result


def _levenshtein_within(a: str, b: str, max_distance: int) -> int:
    """Return exact Levenshtein distance if <= max_distance, else max_distance + 1."""
    if a == b:
        return 0
    if abs(len(a) - len(b)) > max_distance:
        return max_distance + 1
    if len(a) < len(b):
        a, b = b, a

    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        curr = [i] + [0] * len(b)
        row_min = i
        for j, cb in enumerate(b, start=1):
            cost = 0 if ca == cb else 1
            val = min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + cost)
            curr[j] = val
            if val < row_min:
                row_min = val
        if row_min > max_distance:
            return max_distance + 1
        prev = curr

    return prev[-1] if prev[-1] <= max_distance else max_distance + 1


class SpellChecker:
    def __init__(
        self,
        dictionary: dict[str, int],
        max_indexed_distance: int = 2,
        prefix_length: int = 7,
    ):
        self.dictionary = dict(dictionary)
        self._max_indexed_distance = max_indexed_distance
        self._prefix_length = prefix_length
        self._delete_index: dict[str, list[str]] = defaultdict(list)

        if self.dictionary:
            self._min_word_len = min(len(w) for w in self.dictionary)
            self._max_word_len = max(len(w) for w in self.dictionary)
        else:
            self._min_word_len = 0
            self._max_word_len = 0

        for word in self.dictionary:
            prefix = word[: self._prefix_length]
            for key in _deletes(prefix, self._max_indexed_distance):
                self._delete_index[key].append(word)

    def suggest(
        self,
        query: str,
        max_distance: int = 2,
        max_suggestions: int = 5,
    ) -> list[str]:
        """Return up to max_suggestions words within max_distance edits of query.

        Ranked by edit distance ascending, frequency descending, word ascending.
        """
        if max_suggestions <= 0 or max_distance < 0 or not self.dictionary:
            return []

        if max_distance == 0:
            return [query] if query in self.dictionary else []

        qlen = len(query)
        if qlen < self._min_word_len - max_distance or qlen > self._max_word_len + max_distance:
            return []

        if max_distance <= self._max_indexed_distance:
            prefix = query[: self._prefix_length]
            candidates: set[str] = set()
            for key in _deletes(prefix, max_distance):
                bucket = self._delete_index.get(key)
                if bucket:
                    candidates.update(bucket)
        else:
            candidates = set(self.dictionary)

        matches: list[tuple[int, int, str]] = []
        for word in candidates:
            if abs(len(word) - qlen) > max_distance:
                continue
            dist = _levenshtein_within(query, word, max_distance)
            if dist <= max_distance:
                matches.append((dist, -self.dictionary[word], word))

        matches.sort()
        return [word for _, _, word in matches[:max_suggestions]]
