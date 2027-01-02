# Spell Checker

Spell Checker as an AI coding interview: edit distance scans stall at 100,000 words, yet 11 delete lookups plus a tiny check find the exact same top five.

Given a dictionary of words with frequencies and a misspelled query like "tabe", write a spell checker that returns the top five suggestions within two Levenshtein edits. We start with a full dictionary scan that compares "tabe" to "umbrella", then work through every improvement one at a time: why length filtering and early row exits still check nearly 60,000 words on a ten-letter typo, why generating query edits blows up to 23,883 lookups at distance two, and how symmetric delete (SymSpell) meets in the middle with 11 lookups while still verifying exact edit distance so false positives like "beat" stay out.

Then we walk through a real AI coding interview in four short prompts (89 words total): testing our own guess before writing code, building it simply, checking the fast version against a slow scan on 2,500 random queries, and pushing it to 100,000 words where memory blows up until a seven-letter prefix cut brings it down, plus how to defend that seven-letter cut, compare tries against BK-trees, and support adjacent swaps with Damerau-Levenshtein.

- [Watch the video](https://youtu.be/3imlz8Jh5Tw)
- [The whiteboard](https://diagramroom.com/r/Tv0_cy4rS3eYGNKp4Uh_lw), also as a file for Excalidraw: [whiteboard.excalidraw](whiteboard.excalidraw)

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
