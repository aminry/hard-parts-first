# Connect Four

Connect Four as an AI coding interview: Red is three discs from a win, and three sensible rules throw it away.

Write the function that picks the best column in Connect Four, from any board, in two seconds. We start with the three rules most people write first, and fix one thing at a time. Look three ahead. Then one deeper each time, so nobody has to pick a number. Then stop as soon as nothing can change the choice, and find a win that's nine discs away. After that, the code, a bug where the best score is right and the column is wrong, and what to tell the AI when you do this in an AI coding interview.

- [Watch the video](https://youtu.be/wdRz1-iP_TA)
- [The whiteboard](https://diagramroom.com/r/PieqgD9Qf5LwUmzluXmRwQ)

## Try it yourself

Open `starter/` with your coding agent, and send the prompts one after the other, in the same session. Read each answer before you send the next one.

1. [Simple](prompts/1-simple.txt)
2. [Rounds](prompts/2-rounds.txt)
3. [Design](prompts/3-design.txt)
4. [Build](prompts/4-build.txt)

[session.md](session.md) is what Claude Haiku 5.5 answered, and [result/](result) is the code it had at the end.

```bash
cd result && python3 -m unittest
```
