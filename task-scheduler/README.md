# Task Scheduler

Task scheduling with dependencies: some jobs wait for others, two people share the work, and a plan that hits 13 hours hangs a shelf nobody has built yet.

If you came for LeetCode's Task Scheduler (cooldown between equal tasks), this is a different problem. Here each job has a length and jobs it waits for, like a build system or a renovation. How do you find a valid order? What does topological sort miss? Why decide when someone is free? Why isn't biggest-first the answer, and what is critical path scheduling? We climb one fix at a time from 25 hours to 17, 15, and 13.

Then we play through the AI coding interview in four short prompts: checking topological sort on a four-job example before writing any code, building a simple critical-path scheduler with three heaps, checking every rule and comparing against an exact search on 250 small random projects (which catches a four-job case finishing at 6 hours instead of 5), and stress-testing weird and huge inputs (which catches ten million workers allocated for five jobs and fixes it in one line), before two interview follow-ups.

- [Watch the video](https://youtu.be/_dfo2smCoPE)
- [The whiteboard](https://diagramroom.com/r/Pc0nTwP4-7hzc79FEh7NtQ), also as a file for Excalidraw: [whiteboard.excalidraw](whiteboard.excalidraw)

## Try it yourself

Open `starter/` with your coding agent, and send the prompts one after the other, in the same session. Read each answer before you send the next one.

1. [Ask](prompts/1-ask.txt)
2. [Simple](prompts/2-simple.txt)
3. [Check](prompts/3-check.txt)
4. [Doubt](prompts/4-doubt.txt)

[session.md](session.md) is what Gemini Helium answered, and [result/](result) is the code it had at the end.

```bash
cd result && python3 -m unittest
```
