import unittest

from checker import SpellChecker

WORDS = {
    "take": 900,
    "table": 500,
    "tab": 200,
    "able": 800,
    "late": 600,
    "beat": 950,
    "book": 700,
    "milk": 400,
    "frog": 300,
    "calendar": 400,
    "umbrella": 350,
    "a": 5000,
}


class SpellCheckerTest(unittest.TestCase):
    def setUp(self):
        self.checker = SpellChecker(WORDS)

    def test_tabe(self):
        self.assertEqual(
            self.checker.suggest("tabe"),
            ["take", "table", "tab", "able", "late"],
        )

    def test_exact_match_first(self):
        self.assertEqual(self.checker.suggest("table")[0], "table")

    def test_max_distance_one(self):
        self.assertEqual(
            self.checker.suggest("tabe", max_distance=1),
            ["take", "table", "tab"],
        )

    def test_max_suggestions(self):
        self.assertEqual(
            self.checker.suggest("tabe", max_suggestions=2),
            ["take", "table"],
        )

    def test_no_matches(self):
        self.assertEqual(self.checker.suggest("zzzzz"), [])


if __name__ == "__main__":
    unittest.main()
