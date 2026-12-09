# Sweep #24187 — Graphical Descent--Maj--Inv Distributions: Classification and q-Hit Polynomials (`arXiv:2612.10295`, Cycle #2621)

- **Date:** 2026-12-09
- **Paper:** *Graphical Descent--Maj--Inv Distributions: Classification and q-Hit Polynomials*, `arXiv:2612.10295` (`Combinatorics, Permutation Statistics & q-Hit Polynomials (math.CO)`)
- **Contribution:** [#21856 — `contributions/2026-12-09_graphical_descent_maj_inv/NOTE.md`](../contributions/2026-12-09_graphical_descent_maj_inv/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24092` | **Verifier SHA-256:** `1e5d061c923f74475ccc463660a2f72b9d2b0b570e6d53068fec79ff6d3ef123`
- **Verification:** **CLEAN PASS** — `python -W error verify_graphical_descent_maj_inv.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GraphicalDescentMajInv.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact exhaustive S_4 upward-closed inversion complementarity, 24-bijection Carlitz insertion, and Eulerian/stat_U sum (144) checks
- Formalized 20 Init-only Lean 4.36.0 theorems including inv_complementarity, pair_count_step, and upward_closed_gap (ALL_ZERO_BAD)
