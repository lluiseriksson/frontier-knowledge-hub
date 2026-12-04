# Sweep #5504 — Arrayset Revisited: Constructive Lean 4 Universal Bounded Arrayset Insertion Safety proving inserting a fresh element into an arrayset with `n < cap` preserves capacity `n + 1 <= cap` while strictly decrementing free slots `cap - (n + 1) < cap - n` (`arXiv:2612.05746`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** David Hardin (Collins Aerospace) ([arXiv:2612.05746](https://arxiv.org/abs/2612.05746))
- **Contribution:** `contributions/2026-12-04_arrayset-acl2-lean` (#5340)
- **Verification:** Python `0/0/0` (`5d29bc3bae1fa089`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Bounded Arrayset Insertion Safety proving inserting a fresh element into an arrayset with `n < cap` preserves capacity `n + 1 <= cap` while strictly decrementing free slots `cap - (n + 1) < cap - n` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Arrayset Bounded-Capacity Insertion Slot Conservation) (`0/0/0`):** exact arithmetic audit (`5d29bc3bae1fa089`).
