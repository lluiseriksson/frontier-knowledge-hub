# Sweep #6902 — Exact theory of next-token prediction: Constructive Lean 4 Universal Softmax Probability Conservation proving next-token probability mass `tot = pTop + pTail` with nonzero off-top tail mass `1 <= pTail` satisfies `pTop < tot` and `tot - pTop = pTail`. (`arXiv:2611.40496`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Mengyao An, Haiping Huang ([arXiv:2611.40496](https://arxiv.org/abs/2611.40496))
- **Contribution:** `contributions/2026-12-04_next-tok-exact-lean` (#6641)
- **Verification:** Python `0/0/0` (`5ff8fc094fbfbc61`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Softmax Probability Conservation proving next-token probability mass `tot = pTop + pTail` with nonzero off-top tail mass `1 <= pTail` satisfies `pTop < tot` and `tot - pTop = pTail`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Exact Next-Token-Prediction Softmax Simplex Top-vs-Tail Mass Conservation) (`0/0/0`):** exact arithmetic audit (`5ff8fc094fbfbc61`).
