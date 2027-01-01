import unittest

from network import Network
from planner import count_changes, fastest, fastest_with_limit, total_minutes


def small_map():
    network = Network()
    network.add("Office", "Park", 5, "Green")
    network.add("Park", "Beach", 6, "Green")
    network.add("Office", "Bridge", 4, "Red")
    network.add("Bridge", "Beach", 5, "Red")
    network.add("Office", "School", 2, "Blue")
    network.add("School", "Pool", 3, "Blue")
    network.add("Pool", "Beach", 2, "Blue")
    network.add("Bridge", "School", 1, "Green", one_way=True)
    network.add("Beach", "Pier", 3, "Red")
    return network


class PlannerTest(unittest.TestCase):
    def test_more_stops_can_be_faster(self):
        route = fastest(small_map(), "Office", "Beach")
        self.assertEqual([ride.end for ride in route], ["School", "Pool", "Beach"])
        self.assertEqual(total_minutes(route), 7)

    def test_a_change_costs_five_minutes(self):
        self.assertEqual(total_minutes(fastest(small_map(), "Office", "Pier")), 12)
        self.assertEqual(total_minutes(fastest(small_map(), "School", "Pier")), 13)

    def test_one_way(self):
        self.assertEqual(total_minutes(fastest(small_map(), "Bridge", "School")), 1)
        self.assertEqual(total_minutes(fastest(small_map(), "School", "Bridge")), 11)

    def test_limit(self):
        self.assertEqual(total_minutes(fastest_with_limit(small_map(), "School", "Pier", 1)), 13)
        self.assertIsNone(fastest_with_limit(small_map(), "School", "Pier", 0))
        route = fastest_with_limit(small_map(), "Office", "Pier", 0)
        self.assertEqual((total_minutes(route), count_changes(route)), (12, 0))

    def test_nothing_to_do_and_no_way(self):
        self.assertEqual(fastest(small_map(), "Park", "Park"), [])
        self.assertIsNone(fastest(small_map(), "Park", "Moon"))


if __name__ == "__main__":
    unittest.main()
