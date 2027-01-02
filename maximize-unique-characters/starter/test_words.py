"""Starter tests for Maximize Unique Characters."""
from __future__ import annotations
from collections import Counter
import unittest

import words as w

AZ = "abcdefghijklmnopqrstuvwxyz"


def check_valid(word_list: list[str], alphabet: str, picked: list[str]) -> int:
    """Assert `picked` follows all rules and return unique character count."""
    avail = Counter(word_list)
    alpha = set(alphabet)
    used: set[str] = set()
    for word in picked:
        if not word:
            raise AssertionError("empty word in picked")
        if avail[word] <= 0:
            raise AssertionError(f"word not available: {word!r}")
        avail[word] -= 1
        chars = set(word)
        if not chars <= alpha:
            raise AssertionError(f"character outside alphabet in {word!r}")
        if used & chars:
            raise AssertionError(f"shared characters {used & chars} with {word!r}")
        used |= chars
    return len(used)


class TestMaxUnique(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(w.max_unique([], AZ), [])

    def test_disjoint_pair(self):
        picked = w.max_unique(["abc", "def"], AZ)
        self.assertEqual(check_valid(["abc", "def"], AZ, picked), 6)

    def test_one_conflict(self):
        lst = ["abc", "cde", "fgh"]
        picked = w.max_unique(lst, AZ)
        self.assertEqual(check_valid(lst, AZ, picked), 6)

    def test_tied_subset(self):
        lst = ["abcdef", "abc", "def"]
        picked = w.max_unique(lst, AZ)
        self.assertEqual(check_valid(lst, AZ, picked), 6)

    def test_repeated_letters_inside_word(self):
        lst = ["noon", "cat"]
        picked = w.max_unique(lst, AZ)
        self.assertEqual(check_valid(lst, AZ, picked), 5)

    def test_months(self):
        picked = w.max_unique(w.MONTHS, AZ)
        self.assertEqual(check_valid(w.MONTHS, AZ, picked), 12)


if __name__ == "__main__":
    unittest.main()
