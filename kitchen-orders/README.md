# Kitchen Orders

A scheduling problem from AI coding interviews: two dishes, three stations, and a plan that follows every rule and still takes five minutes too long.

Write schedule(order) so the last dish finishes as early as possible. Why does planning whole dishes take 16 minutes while the same kitchen can finish in 11? Why does a smarter greedy tie-breaker get 11 on two dishes and still fail when a second steak arrives? How does backtracking guarantee 11, how does a station floor (branch and bound) cut 68 blocks down to 23 and 369,600 ways down to 6 finished plans, and why does a floor that's too high silently lose every 11-minute plan? Then we work through the real AI coding interview in five short prompts (109 words total): asking for options first, building a 50-line slow solver we can read, adding one simple lower bound, checking fast against slow on 206 orders, and stress-testing six kebabs until a loose floor times out and two short fixes bring it down to 0.1 ms, before handling swapping chefs, 50 dishes, and OR-Tools.

- [Watch the video](https://youtu.be/9xEH5tNXiiY)
- [The whiteboard](https://diagramroom.com/r/LJtPl9hlHi_Ijw_HZvW-Cg), also as a file for Excalidraw: [whiteboard.excalidraw](whiteboard.excalidraw)

## Try it yourself

Open `starter/` with your coding agent, and send the prompts one after the other, in the same session. Read each answer before you send the next one.

1. [Options ask](prompts/1-options-ask.txt)
2. [Simple](prompts/2-simple.txt)
3. [Speedup](prompts/3-speedup.txt)
4. [Check](prompts/4-check.txt)
5. [Stress](prompts/5-stress.txt)

[session.md](session.md) is what Gemini Helium answered, and [result/](result) is the code it had at the end.

```bash
cd result && python3 -m unittest
```
