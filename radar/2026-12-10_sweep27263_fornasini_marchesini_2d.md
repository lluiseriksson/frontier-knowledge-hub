# Sweep #27263 — Boundary Conditions, Structural Stability, and Attractivity of Fornasini--Marchesini Systems (`arXiv:2612.09267`, Cycle #3027)

- **Date:** 2026-12-10
- **Paper:** *Boundary Conditions, Structural Stability, and Attractivity of Fornasini--Marchesini Systems*, `arXiv:2612.09267` (`Dynamical Systems (math.DS)`)
- **Contribution:** [#24542 — `contributions/2026-12-10_fornasini_marchesini_2d/NOTE.md`](../contributions/2026-12-10_fornasini_marchesini_2d/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27168` | **Verifier SHA-256:** `999dc2cccc534a956a17ac5a6570a0ffd5af0e7fe79d1b0d0ac2b5c3356efe45`
- **Verification:** **CLEAN PASS** — `python -W error verify_fornasini_marchesini.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FornasiniMarchesini2D.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q 2x2 matrix suites over 5x5 lattice matching eq:representation boundary sums against 2D recursion and verifying contractive shell decay
- Formalized 20 Init-only Lean 4.36.0 theorems including fm_rep_two_one, fm_rep_one_two, and fm_pascal_weight_step (ALL_ZERO_BAD)
