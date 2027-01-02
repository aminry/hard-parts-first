# Battleship

Battleship coding interview: hide two 3-cell ships on a 10x10 board, and a row-by-row scan averages 72 shots when the bar is 50.

Start with the simplest Battleship algorithm that passes the 6x6 test, then cut the shot count one fix at a time. Why does hunt and target still average 64 shots? Why does classic checkerboard waste a third of the hunt when every ship is 3 cells long, and how does stride-3 parity drop the average to 30? Why does a fixed diagonal still fire into dead pockets, and how does counting valid ship placements drop it to 27 shots on average, within 0.2 shots of tracking all 11,884 exact pairs?

Then we run the AI coding interview in four short prompts (82 words total): asking for simple options first, building a short placement-counting solver, stress-testing 3,400 boards across touching ships and mixed fleets, and chasing the one losing suite to uncover a touching-ship bug that green tests missed.

- [Watch the video](https://youtu.be/Hhi8yajJdSY)
- [The whiteboard](https://diagramroom.com/r/lQg3jxmgUITN682phY7NQw), also as a file for Excalidraw: [whiteboard.excalidraw](whiteboard.excalidraw)

## Try it yourself

Open `starter/` with your coding agent, and send the prompts one after the other, in the same session. Read each answer before you send the next one.

1. [Ask](prompts/1-ask.txt)
2. [Build](prompts/2-build.txt)
3. [Stress](prompts/3-stress.txt)
4. [Audit](prompts/4-audit.txt)

[session.md](session.md) is what Gemini Helium answered, and [result/](result) is the code it had at the end.

```bash
cd result && python3 -m unittest
```
