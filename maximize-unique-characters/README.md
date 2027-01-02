# Maximize Unique Characters

Pick non-overlapping words to cover the most unique letters (the general form of LeetCode 1239). Greedy stops at 9 of 12 tiles, and 11 is possible.

Write max_unique(words, alphabet) to return a subset of words that lights up the most letter tiles with no shared letters. We start with the simplest version that works, biggest word first, and wizard plus bus stops at 9 while blocking five other words. Why doesn't sorting by fewest conflicts fix it either? How does backtracking find 11 in 17 placements, and why does a remaining-sum ceiling still waste every branch after draw? How does a suffix-union ceiling packed into one bitmask cut 17 placements down to 5, and on an 80-word list over A to Z cut 88,691 down to 2,543? Then we take the same problem into a real four-prompt AI coding session (87 words total): ask before coding, build a 60-line simple version, verify it against brute force on 511 cases, and push until big inputs break it. Even after all 511 small checks pass, 1,200 single-letter words hit RecursionError and 200 three-letter words time out chasing 26 when only 24 is possible, fixed in 76 lines with an explicit stack, compatible-only filtering, and a greatest-common-divisor ceiling.

- [Watch the video](https://youtu.be/Muo6dkBPRws)
- [The whiteboard](https://diagramroom.com/r/sznzxbe1NLmpO_wI9FaC5w), also as a file for Excalidraw: [whiteboard.excalidraw](whiteboard.excalidraw)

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
