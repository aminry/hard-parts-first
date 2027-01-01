# Route Planner

You get a network of train stations and rides between them.
Each ride has a start station, an end station, a number of minutes, and a line name.
Some rides go only one way, and two lines can run between the same two stations.

Write two functions in `planner.py`:

- `fastest(network, start, end)` returns the route with the fewest total minutes.
- `fastest_with_limit(network, start, end, max_changes)` does the same, with at most `max_changes` line changes.

Every time you switch to a different line, it costs 5 extra minutes.
Getting on the first train is free.
Ride times are never negative.
Return `[]` if `start` is `end`, and `None` if there is no valid route.

Networks can have hundreds of stations.
`network.py` works, don't change it.
Your code also gets networks that aren't in `test_planner.py`.
