# Task Scheduler

You get a list of jobs.
Each job has a name, how many hours it takes, and the names of the jobs it has to wait for.

Write two functions in `planner.py`:

- `job_order(jobs)` returns every job name once, never before a job it waits for.
- `plan(jobs, people)` returns a list of shifts saying who does what, and when. The last job should end as early as possible.

Rules:

- `people` is at least 1, numbered `0` to `people - 1`.
- One job at a time per person.
- A job isn't split or shared: one person works on it from `start` to `start + hours`.
- A job can start only once every job it waits for has ended.
- Hours are whole numbers above zero, and everyone works at the same speed.
- Every job named in `waits_for` is in `jobs`, and job names are unique.
- If jobs wait for each other in a cycle, raise `ValueError`.

Projects can have hundreds of jobs.
Your code also gets projects that aren't in `test_planner.py`.
