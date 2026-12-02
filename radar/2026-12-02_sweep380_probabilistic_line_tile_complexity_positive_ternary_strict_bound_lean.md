# Sweep #380 — Tile Complexity of Probabilistic Line Assembly: Zero-Dependency Lean 4 Proof of Positive-Ternary Markov Recurrence & Universal Strict 3^{m-1} < N^3 Bound (`arXiv:2612.01022`)

- **Date (UTC):** 2026-12-02T17:49:41Z
- **Original author(s):** Divya Bajaj, Bin Fu & Robert Schweller (UTRGV) ([arXiv:2612.01022](https://arxiv.org/abs/2612.01022))
- **Contribution:** `contributions/2026-12-02_probabilistic-line-tile-complexity-positive-ternary-strict-bound-lean` (#362)
- **Verification:** Python `0/0/0` (`f7a1663f7188f5b1`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Universal Strict Sharpening (`3^{m-1} < N^3`, i.e. `m < 3 log_3(N) + 1` Strictly for All `N >= 2`):** proved in zero-dependency, zero-`Classical.choice` Lean 4 via `2N >= (2a_1+1)*3^{k-1} + 1` and the three exact cubic gaps `24 < 27`, `72 < 125`, `216 < 343` (with zero external axioms!).
  - **Exact Rational Bellman Verification Over `N = 1..2000`:** verifies `E[L] = N` identically across all `2000` targets, per-state Bellman equations for `N <= 100`, and Section 3.1.2's worked example `N = 100`, `99 = (3,1,2,3)_3^+`, `m = 13`.
