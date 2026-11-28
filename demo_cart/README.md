# demo_cart

A tiny project with two failing tests, for the episode 53 demo.

```sh
cd demo_cart
npm test                          # 2 failing: applyDiscount subtracts the percentage
../.venv/bin/python ../mini_claude_code.py   # setup: see ../README.md
```

To reset after a run: `git checkout src/cart.ts`, or copy `src/cart.ts` back from `cart.ts.orig`.
