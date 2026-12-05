# Sweep #6570 — The Cost of Balance in Order-Sampled Model Comparisons: Constructive Lean 4 Universal Order-Balance Imbalance Identity proving forward `(A, B)` and reverse `(B, A)` comparison counts `(nAB, nBA)` obey `min nAB nBA + Int.natAbs ((nAB : Int) - (nBA : Int)) = max nAB nBA`, achieving exact order balance iff `nAB = nBA`. (`arXiv:2612.04425`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Ricardo Fitas ([arXiv:2612.04425](https://arxiv.org/abs/2612.04425))
- **Contribution:** `contributions/2026-12-04_ord-samp-bal-lean` (#6309)
- **Verification:** Python `0/0/0` (`16d123e190282903`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Order-Balance Imbalance Identity proving forward `(A, B)` and reverse `(B, A)` comparison counts `(nAB, nBA)` obey `min nAB nBA + Int.natAbs ((nAB : Int) - (nBA : Int)) = max nAB nBA`, achieving exact order balance iff `nAB = nBA`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Order-Sampled Model Comparison Forward-Reverse Position Balance Identity) (`0/0/0`):** exact arithmetic audit (`16d123e190282903`).
