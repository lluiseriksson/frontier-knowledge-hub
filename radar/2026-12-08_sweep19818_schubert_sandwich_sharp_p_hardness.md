# Sweep #19818 — A Schubert Sandwich: #P-Hardness and Conditional Completeness (`arXiv:2612.11453`, Cycle #1811)

- **Date:** 2026-12-08
- **Paper:** *A Schubert Sandwich: #P-Hardness and Conditional Completeness*, `arXiv:2612.11453` (`Algebraic Combinatorics & Counting Complexity (math.CO, cs.CC)`)
- **Contribution:** [#18322 — `contributions/2026-12-08_schubert_sandwich_sharp_p_hardness/NOTE.md`](../contributions/2026-12-08_schubert_sandwich_sharp_p_hardness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19848` | **Verifier SHA-256:** `c75fba703ccdb005ca55d554596e7a8a6a39210f11b2e79719f18312dc77ad6e`
- **Verification:** **CLEAN PASS** — `python -W error verify_schubert_sandwich_sharp_p_hardness.py` -> `CHECKS=9`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SchubertSandwichSharpPHardness.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Coxeter spaced-cut permutation commutation and Lehmer length additivity ell(v) = S * r alongside bipartite orientation counts matching #SAT mod 2^s
- Formalized 20 Init-only Lean 4.36.0 theorems for spaced-cut index separation k_{p+1} - k_p >= r + 1, block length additivity, and degree cap d <= 4 (ALL_ZERO_BAD)
