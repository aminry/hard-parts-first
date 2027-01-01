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
        shifts = plan(ROOM, 2)
        self.assert_valid_plan(ROOM, 2, shifts)
        self.assertEqual(finish(shifts), 13)

    def assert_valid_plan(self, jobs, people, shifts):
        by_name = {j.name: j for j in jobs}
        self.assertEqual(len(shifts), len(jobs))
        seen = {}
        per_person = {}
        for s in shifts:
            self.assertIn(s.job, by_name)
            self.assertNotIn(s.job, seen)
            self.assertTrue(0 <= s.person < people)
            self.assertGreaterEqual(s.start, 0)
            self.assertEqual(s.end, s.start + by_name[s.job].hours)
            seen[s.job] = s
            per_person.setdefault(s.person, []).append(s)

        for job in jobs:
            for dep in job.waits_for:
                self.assertGreaterEqual(seen[job.name].start, seen[dep].end)

        for p_shifts in per_person.values():
            p_shifts.sort(key=lambda s: s.start)
            for a, b in zip(p_shifts, p_shifts[1:]):
                self.assertLessEqual(a.end, b.start)

    def test_empty(self):
        self.assertEqual(job_order([]), [])
        self.assertEqual(plan([], 2), [])

    def test_self_and_partial_cycles(self):
        self_cycle = [Job("a", 1, ("a",))]
        with self.assertRaises(ValueError):
            job_order(self_cycle)
        with self.assertRaises(ValueError):
            plan(self_cycle, 2)

        partial = [Job("root", 1), Job("a", 1, ("b",)), Job("b", 1, ("a",)), Job("leaf", 1, ("a",))]
        with self.assertRaises(ValueError):
            job_order(partial)
        with self.assertRaises(ValueError):
            plan(partial, 2)

    def test_huge_people_and_durations(self):
        jobs = [Job("a", 10**12), Job("b", 10**12, ("a",)), Job("c", 5 * 10**11)]
        shifts = plan(jobs, 10**9)
        self.assert_valid_plan(jobs, 10**9, shifts)
        self.assertEqual(finish(shifts), 2 * 10**12)

    def test_duplicate_waits_for(self):
        jobs = [Job("a", 2), Job("b", 3, ("a", "a"))]
        self.assertEqual(job_order(jobs), ["a", "b"])
        shifts = plan(jobs, 2)
        self.assert_valid_plan(jobs, 2, shifts)
        self.assertEqual(finish(shifts), 5)

    def test_deep_chain(self):
        jobs = [Job("j0", 1)] + [Job(f"j{i}", 1, (f"j{i-1}",)) for i in range(1, 2000)]
        shifts = plan(jobs, 4)
        self.assert_valid_plan(jobs, 4, shifts)
        self.assertEqual(finish(shifts), 2000)

    def test_dense_dag(self):
        jobs = [Job(f"j{i}", (i % 5) + 1, tuple(f"j{k}" for k in range(i))) for i in range(300)]
        shifts = plan(jobs, 5)
        self.assert_valid_plan(jobs, 5, shifts)


if __name__ == "__main__":
    unittest.main()
