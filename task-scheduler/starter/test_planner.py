import unittest

from planner import Job, job_order, plan

ROOM = [
    Job("lamp", 2),
    Job("paint", 4, ("clear",)),
    Job("hang shelf", 1, ("paint", "build shelf")),
    Job("cut boards", 3),
    Job("clear", 1),
    Job("furniture", 3, ("hang shelf", "lay floor")),
    Job("build shelf", 6),
    Job("lay floor", 5, ("paint", "cut boards")),
]


def finish(shifts):
    return max((s.end for s in shifts), default=0)


class PlannerTest(unittest.TestCase):
    def test_order(self):
        order = job_order(ROOM)
        self.assertEqual(sorted(order), sorted(j.name for j in ROOM))
        for job in ROOM:
            for w in job.waits_for:
                self.assertLess(order.index(w), order.index(job.name))

    def test_cycle(self):
        cycle = [Job("a", 1, ("b",)), Job("b", 1, ("a",))]
        with self.assertRaises(ValueError):
            job_order(cycle)

    def test_one_person_does_everything(self):
        self.assertEqual(finish(plan(ROOM, 1)), 25)

    def test_two_people_share(self):
        jobs = [Job("a", 2), Job("b", 2), Job("c", 1, ("a",))]
        self.assertEqual(finish(plan(jobs, 2)), 3)

    def test_room_finishes_in_13(self):
        self.assertEqual(finish(plan(ROOM, 2)), 13)


if __name__ == "__main__":
    unittest.main()
