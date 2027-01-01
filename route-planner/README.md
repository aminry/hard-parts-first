# Route Planner

Route planner with Dijkstra's algorithm, where changing trains costs five minutes. The usual version runs, and it still puts you on the wrong train.

You get stations, rides with a time and a line, and five extra minutes every time you switch lines. Find the fastest route, and then find it again with a limit on the changes. Why isn't the route with the fewest stops the fastest? Why does plain Dijkstra miss the best route when transfers cost time? What has to go on the note (the state), and why does a change limit break it again?

We climb one fix at a time, from 36 minutes (fewest stops) to 28 (station-only Dijkstra) to 24 (track station and line), and 29 with at most one change (track station, line, and changes used). The rule behind every step is the same: two arrivals can share a note only if what comes next is the same for both.

Then we play through the AI coding interview in four short prompts: checking Dijkstra on a small example before writing any code, building both functions simply in 68 lines, comparing them against brute force on 300 small random maps, and asking what the green check never tested. That catches a huge-limit state explosion on unreachable routes (4,005 notes bouncing between two stops at limit 1,000), fixed by a small min_changes dictionary that brings it down to 7 notes for a thousand changes or a million, before two interview follow-ups.

- [Watch the video](https://youtu.be/EksbrdIwvSs)
- [The whiteboard](https://diagramroom.com/r/cXSaKUQSZ_vknhqVaI2sDg), also as a file for Excalidraw: [whiteboard.excalidraw](whiteboard.excalidraw)

## Try it yourself

Open `starter/` with your coding agent, and send the prompts one after the other, in the same session. Read each answer before you send the next one.

1. [Ask](prompts/1-ask.txt)
2. [Build](prompts/2-build.txt)
3. [Check](prompts/3-check.txt)
4. [Doubt](prompts/4-doubt.txt)

[session.md](session.md) is what Gemini Helium answered, and [result/](result) is the code it had at the end.

```bash
cd result && python3 -m unittest
```
