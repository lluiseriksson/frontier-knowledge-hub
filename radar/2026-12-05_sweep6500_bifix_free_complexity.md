# Sweep #6500 — Complexity of Regular Bifix-Free Languages (`arXiv:1701.03768`, Cycle #468)

- **Date:** 2026-12-05
- **Paper:** *Complexity of regular bifix-free languages*, `arXiv:1701.03768` (`cs.FL / math.CO`)
- **Contribution:** [#6287 — `contributions/2026-12-05_bifix_free_complexity/NOTE.md`](../contributions/2026-12-05_bifix_free_complexity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6525` | **Lemma ID:** `LEM-2026-12-05-333315828`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `9a082f9cd53bc1b7ad89e0ed1963a5ad2f55d4ae2f86cd26cd2d65890896886e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Enumerated W_bf^{>=6}(6) completely (213 transformations = 5^3+4^3+3*2^3), verifying semigroup closure across all 45,369 compositions, zero colliding pairs, and full Q_M focusing.
Explicitly determinized and Moore-minimized DFAs from ternary universal witness D_n(a,b,c) at n in {7,8,9} and (7,8), reproducing exact tight bounds: star {6,7,8}, rev {18,34,66}, union 41, sym_diff 41, intersection 23, difference 27, product 13.
Verified n=6 reversal magic-number freedom for all alpha in [6,10] and exact atom upper bounds {1:15, 2:18, 3:10} alongside 20 zero-axiom Lean 4.36.0 theorems.
