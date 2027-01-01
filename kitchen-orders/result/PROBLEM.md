# Kitchen Orders

A kitchen has three stations: `prep` (2 minutes), `board` (3 minutes), and `grill` (4 minutes).
An order is a list of dishes.
Each dish has a name and one or more stations it has to visit in order.

Write `schedule(order)` in `kitchen.py`.
It returns a list of `Block`s saying which dish is at which station, and when it starts and ends.
The last step should end as early as possible.

Rules:

- A dish does its steps in order, one at a time.
- A station fits one dish at a time.
- Once a step starts, it runs straight through (`end - start == MINUTES[station]`), and `start >= 0`.
- Moving a dish from one station to the next takes no time.
- The whole order is known at the start.
- An empty order returns `[]`.
- Every step uses a station in `MINUTES`.

Orders can have custom recipes and a full table of dishes, not just one or two.
Your code also gets orders that aren't in `test_kitchen.py`.
