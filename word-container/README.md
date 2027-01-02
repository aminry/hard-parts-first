# Word Container

Word Container in an AI coding interview: pairs, hash sets, and tries each break on a different input shape, and the linear Aho-Corasick fix has a quiet bug.

Given a list of words, return every word that contains a strictly shorter word from the list as a substring, keeping input order. Why does checking every pair fall over at 10,000 words? Why does slicing substrings into a hash set flip from winning to losing on long words? Why does a plain trie stop dead ends fast and still collapse on shared prefixes? How does Aho-Corasick simplify to one flag per node here, why is the BFS failure-link loop still O(S), and why does adding "party" make "depart" vanish if you only check one hop? We climb all four versions on one 6-word list, trace the bug, run a real four-prompt AI session where small tests turn green while peak memory hits 146.7 MB, and finish with two interview follow-ups.

- [Watch the video](https://youtu.be/sBrEOl5k9C8)
- [The whiteboard](https://diagramroom.com/r/6R-vP3JLbtrOTw19H5LhDw), also as a file for Excalidraw: [whiteboard.excalidraw](whiteboard.excalidraw)

## Try it yourself

Open `starter/` with your coding agent, and send the prompts one after the other, in the same session. Read each answer before you send the next one.

1. [Options ask](prompts/1-options-ask.txt)
2. [Build](prompts/2-build.txt)
3. [Check](prompts/3-check.txt)
4. [Scale](prompts/4-scale.txt)

[session.md](session.md) is what Gemini Helium answered, and [result/](result) is the code it had at the end.

```bash
cd result && python3 -m unittest
```
