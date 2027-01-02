# Card Game

Card Game AI coding interview: clear three cards adding to a target, hit 32 turns on 100 cards, and watch a rule that passes every test collapse on target 30.

You get a grid of face-up cards and write a Solver that clears triples summing to a target. On the 100-card test (values 1 to 25, target 39), 33 turns is the ceiling and 32 is the bar. We start with three nested loops stalling at 31 turns, then answer the questions every candidate hits: why does sorted 3-Sum score worse than brute force at 28? Why does position lookahead hoard duplicates and evaluate 4,900 moves on turn 1? How does a 25-stack value histogram shrink 4,900 moves to 85 and glide to 33 out of 33? Then we play through a real four-prompt AI coding interview (85 words total): how do you ask before writing code, measure a rule of thumb against an exact search, catch a passing rule that drops to 19 and loses to basic 3-Sum's 22 when the target shifts to 30, and fix it by deleting a seven-line filter?

- [Watch the video](https://youtu.be/Xpnp-gAJrIA)
- [The whiteboard](https://diagramroom.com/r/9pg2xoePkJ1mYdj4r_TAWA), also as a file for Excalidraw: [whiteboard.excalidraw](whiteboard.excalidraw)

## Try it yourself

Open `starter/` with your coding agent, and send the prompts one after the other, in the same session. Read each answer before you send the next one.

1. [Ask](prompts/1-ask.txt)
2. [Build](prompts/2-build.txt)
3. [Exact](prompts/3-exact.txt)
4. [Weird](prompts/4-weird.txt)

[session.md](session.md) is what Gemini Helium answered, and [result/](result) is the code it had at the end.

```bash
cd result && python3 -m unittest
```
