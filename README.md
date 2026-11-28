# toy-harness

Slides and demo code for **"How Claude Code works"** (episode 53, in Persian).

- `index.html`: the slide deck. Open it in a browser. → / Space go forward, ← goes back, F toggles fullscreen, `#N` in the URL opens slide N.
- `mini_claude_code.py`: a tool-use agent loop in about 60 lines (three tools: run_tests, read_file, write_file). It asks before writing a file.
- `demo_cart/`: a tiny TypeScript project with two failing tests for the agent to fix.

## Run the demo

Needs Node 22+ (runs TypeScript directly with `node --test`) and Python 3.10+.

```sh
python3 -m venv .venv && .venv/bin/pip install anthropic
export ANTHROPIC_API_KEY=...
cd demo_cart
npm test                              # 3 passed, 2 failed
../.venv/bin/python ../mini_claude_code.py
npm test                              # 5 passed
```

Reset after a run: `git checkout demo_cart/src/cart.ts`

## Notes

Facts on the slides come from Anthropic's Claude Code docs and engineering posts. A few slides also use unofficial analyses of the leaked Claude Code source; those are labeled on the slide. The sources slide lists both.
