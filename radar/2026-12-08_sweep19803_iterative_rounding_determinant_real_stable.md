# Sweep #19803 — Iterative Rounding for Determinant Maximization and Real Stable Polynomials (`arXiv:2612.11506`, Cycle #1796)

- **Date:** 2026-12-08
- **Paper:** *Iterative Rounding for Determinant Maximization and Real Stable Polynomials*, `arXiv:2612.11506` (`Combinatorial Optimization & Real Stable Polynomials (cs.DS, math.OC)`)
- **Contribution:** [#18307 — `contributions/2026-12-08_iterative_rounding_determinant_real_stable/NOTE.md`](../contributions/2026-12-08_iterative_rounding_determinant_real_stable/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19833` | **Verifier SHA-256:** `bb4033f0f076975f385db7371be68906fed501d6d0089430442f4dd1b685dfa1`
- **Verification:** **CLEAN PASS** — `python -W error verify_iterative_rounding_determinant_real_stable.py` -> `CHECKS=27`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true IterativeRoundingDeterminantRealStable.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Cauchy-Binet multilinear determinant identity det(sum x_i v_i v_i^T) = sum_{|S|=d} det(V_S)^2 prod x_i over Q and regularizer bounds 2 H_+ - 9 H_- <= m/6
- Formalized 20 Init-only Lean 4.36.0 theorems for capped regularizer bounds min(g1,g2) <= 14d, phase threshold 12d < 14d separation, and 2x2 squared-minor nonnegativity (ALL_ZERO_BAD)
