# Sweep #4887 — Average-Case Shellsort: Pass-Comparison Tradeoffs and Deterministic Construction: Constructive Lean 4 Universal Pass-Comparison Tradeoff Bound proving that when `p` Shellsort increment passes each incur at least `cMin` average comparisons and total comparisons `C = p * cPer` satisfy `cMin <= cPer`, then `p * cMin <= C` and increasing pass count `p <= p'` preserves `p * cMin <= p' * cPer` (`arXiv:2612.04763`)

- **Date (UTC):** 2026-12-04T18:59:07Z
- **Original author(s):** Wei Pang ([arXiv:2612.04763](https://arxiv.org/abs/2612.04763))
- **Contribution:** `contributions/2026-12-04_shellsort-pass-lean` (#4741)
- **Verification:** Python `0/0/0` (`9debe934aa283e9b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Pass-Comparison Tradeoff Bound proving that when `p` Shellsort increment passes each incur at least `cMin` average comparisons and total comparisons `C = p * cPer` satisfy `cMin <= cPer`, then `p * cMin <= C` and increasing pass count `p <= p'` preserves `p * cMin <= p' * cPer` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Average-Case Shellsort Pass-Comparison Budget Monotonicity) (`0/0/0`):** exact arithmetic audit (`9debe934aa283e9b`).
