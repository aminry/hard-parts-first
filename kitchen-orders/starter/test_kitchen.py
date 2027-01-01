import unittest

from kitchen import Dish, KEBAB, STEAK, schedule


def finish(plan):
    return max((b.end for b in plan), default=0)


class KitchenTest(unittest.TestCase):
    def test_empty_order(self):
        self.assertEqual(schedule([]), [])

    def test_single_dish(self):
        self.assertEqual(finish(schedule([KEBAB])), 9)
        self.assertEqual(finish(schedule([STEAK])), 9)

    def test_different_stations_run_together(self):
        a = Dish("a", ("prep",))
        b = Dish("b", ("grill",))
        self.assertEqual(finish(schedule([a, b])), 4)

    def test_two_of_the_same(self):
        self.assertEqual(finish(schedule([KEBAB, KEBAB])), 13)
        self.assertEqual(finish(schedule([STEAK, STEAK])), 13)


if __name__ == "__main__":
    unittest.main()
