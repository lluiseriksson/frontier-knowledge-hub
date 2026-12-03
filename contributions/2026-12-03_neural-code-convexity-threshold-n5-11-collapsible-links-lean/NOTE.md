# Sharp n = 5 Threshold for Non-Monotonicity of Closed Convexity & Locally Good Non-Convex Neural Codes: Independent Lean 4 Kernel Collapse of All 11 Missing Links of C_5'

- **Original Paper:** Weida Liu, [arXiv:2612.03391](https://arxiv.org/abs/2612.03391)
- **Date (UTC):** 2026-12-03T05:43:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4e63024399f718f9`), Lean 4.36.0 `3/3` (**propext-only, `0 Quot.sound`, `0 Classical.choice`**)
- **Files:** [`src/verify_neural_code_convexity_threshold.py`](src/verify_neural_code_convexity_threshold.py), [`lean/NeuralCodeConvexityThreshold.lean`](lean/NeuralCodeConvexityThreshold.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Weida Liu ([arXiv:2612.03391](https://arxiv.org/abs/2612.03391), *Sharp Threshold for Non-Monotonicity of Closed Convexity and Locally Good Non-Convex Neural Codes*) refutes Conjecture 3.13 of Gambacini-Jeffs-Macdonald-Shiu (2022) at the sharp threshold `n = 5` neurons via `C_4 subsetneq C_5' = C_4 U {25}` (12 and 13 codewords, max size 4, identical simplicial complex `Delta(C_4) = Delta(C_5')`), proving `C_4` is closed convex in `R^2`, `C_5'` is locally good with all 11 missing nonempty faces having elementary collapsible links, and `C_5'` is neither open nor closed convex in any `R^d`.

## Our Verified Contribution

1. **Independent Zero-Dependency Lean 4 Kernel Elementary Collapse of ALL 11 Missing Links of `C_5'` (Lean 4 `3/3`, propext-only, `0 Quot.sound`, `0 Classical.choice`):** Independently certifies directly inside the Lean 4.36.0 kernel (without Mathlib!) on all `2^5 = 32` neuron bitmasks: (a) `|C_4| = 12, |C_5'| = 13`, `25 not in C_4`, `Delta(C_4) = Delta(C_5')` (24 faces, facets `{2345, 123, 134, 145}`), and exactly `11` missing nonempty faces in `C_5'`; (b) explicit kernel-executed elementary simplicial collapse reducing EVERY ONE of the 11 links `lk_Delta(sigma)` via free-face removals down to a single 0-simplex with `chi = 1` (independently certifying local goodness of `C_5'`!); and (c) exact facet-intersection witness showing `25` lies only in facet `2345` (non-maximal, non-intersection addition).
2. **Exact Bitmask Simplicial-Link, Euler-Characteristic & Collapse-Step Audit (Python `0/0/0`):** Audits all 11 missing nonempty links of `C_5'`, all 12 missing nonempty links of `C_4`, and `lk(25) = {3, 4, 34}` (1-simplex collapse).
