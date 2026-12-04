# Sweep #4097 — Pruning Redundant Literals in Tsetlin Machines via Minimal Co-Firing Clauses: Constructive Lean 4 Universal Tsetlin-clause compression proving pruning redundant literals per clause (`lPruned < lFull`) across `1 <= C` co-firing clauses strictly reduces total evaluated literals (`C * lPruned < C * lFull`) (`arXiv:2612.01468`)

- **Date (UTC):** 2026-12-04T09:45:13Z
- **Original author(s):** Kunal Dumbre, Mayur Shende, Ole-Christoffer Granmo, Lei Jiao ([arXiv:2612.01468](https://arxiv.org/abs/2612.01468))
- **Contribution:** `contributions/2026-12-04_tsetlin-lit-prune-lean` (#3997)
- **Verification:** Python `0/0/0` (`0433cbdcb7f56882`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Tsetlin-clause compression proving pruning redundant literals per clause (`lPruned < lFull`) across `1 <= C` co-firing clauses strictly reduces total evaluated literals (`C * lPruned < C * lFull`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Tsetlin-Machine Redundant-Literal Pruning Dominance) (`0/0/0`):** exact arithmetic audit (`0433cbdcb7f56882`).
