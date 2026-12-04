# Sweep #5118 — Online Planning for Continuous Robust POMDPs with Formal Guarantees: Constructive Lean 4 Universal Robust-POMDP Value-Bracket Selection proving that if action `a1` has certified worst-case lower bound `lb1` exceeding action `a2`'s upper bound `ub2` (`ub2 < lb1`) with `v2 <= ub2` and `lb1 <= v1`, then true robust value strictly favors `a1` (`v2 < v1`) (`arXiv:2612.05173`)

- **Date (UTC):** 2026-12-04T19:00:26Z
- **Original author(s):** Elad Caduri Kalif, Vadim Indelman ([arXiv:2612.05173](https://arxiv.org/abs/2612.05173))
- **Contribution:** `contributions/2026-12-04_rob-pomdp-plan-lean` (#4972)
- **Verification:** Python `0/0/0` (`5b035df8dd295ab2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Robust-POMDP Value-Bracket Selection proving that if action `a1` has certified worst-case lower bound `lb1` exceeding action `a2`'s upper bound `ub2` (`ub2 < lb1`) with `v2 <= ub2` and `lb1 <= v1`, then true robust value strictly favors `a1` (`v2 < v1`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Continuous Robust-POMDP Online-Planning Value-Bracket Soundness Bound) (`0/0/0`):** exact arithmetic audit (`5b035df8dd295ab2`).
