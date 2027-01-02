import unittest
from container import find_containers


class TestFindContainers(unittest.TestCase):
    def test_basic_examples(self):
        self.assertEqual(
            find_containers(["apple", "app", "banana", "nana"]),
            ["apple", "banana"],
        )
        self.assertEqual(
            find_containers(["work", "worker", "rework"]),
            ["worker", "rework"],
        )
        self.assertEqual(find_containers(["cat", "dog", "bird"]), [])

    def test_proper_means_strictly_shorter(self):
        self.assertEqual(find_containers(["app", "app"]), [])
        self.assertEqual(find_containers(["apple", "app", "apple"]), ["apple", "apple"])


if __name__ == "__main__":
    unittest.main()
