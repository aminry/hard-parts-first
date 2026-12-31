# Connect Four

Connect Four as an AI coding interview: Red is three discs from a win, and three sensible rules throw it away.

Write the function that picks the best column in Connect Four, from any board, in two seconds. We start with the three rules most people write first, and fix one thing at a time: look three ahead, then one deeper each time so nobody has to pick a number, then stop as soon as nothing can change the choice, and find a win nine discs away.

Then we play through the AI coding interview in five short prompts (88 words total), starting without knowing how a solver works: asking for options first, building the simplest version, cutting what we can't defend, checking the fast solver against the slow one, and asking what a green check can't see, uncovering a real timeout bug that leaves 12 stray discs on the board.

- [Watch the video](https://youtu.be/-CPK3zgwVoE)
- [The whiteboard](https://diagramroom.com/r/PieqgD9Qf5LwUmzluXmRwQ), also as a file for Excalidraw: [whiteboard.excalidraw](whiteboard.excalidraw)

## Try it yourself

Open `starter/` with your coding agent, and send the prompts one after the other, in the same session. Read each answer before you send the next one.

1. [Ask](prompts/1-ask.txt)
2. [Simple](prompts/2-simple.txt)
3. [Further](prompts/3-further.txt)
4. [Check](prompts/4-check.txt)
5. [Doubt](prompts/5-doubt.txt)

[session.md](session.md) is what Gemini Helium answered, and [result/](result) is the code it had at the end.

```bash
cd result && python3 -m unittest
```
