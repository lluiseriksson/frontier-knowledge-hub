# Sweep #25246 — Secant spreads and transversal closures: point-line operators beyond the plane (`arXiv:2612.09891`, Cycle #2790)

- **Date:** 2026-12-09
- **Paper:** *Secant spreads and transversal closures: point-line operators beyond the plane*, `arXiv:2612.09891` (`Combinatorial & Projective Geometry, Secant Spreads & D_4 Klein Points (math.CO, math.AG)`)
- **Contribution:** [#22810 — `contributions/2026-12-09_secant_spreads_transversal_d4/NOTE.md`](../contributions/2026-12-09_secant_spreads_transversal_d4/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25151` | **Verifier SHA-256:** `4a6c7f7c14e65d936fdc7b6999a24b3a542d288d1edb6106803d5bc97959c3e8`
- **Verification:** **CLEAN PASS** — `python -W error verify_secant_spreads_d4.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SecantSpreadsD4.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact combinatorial suites covering D_4 root system 6-line bisecant partition (12 pts), F_3 plane incidence balance (36), and P^4 polar dims
- Formalized 20 Init-only Lean 4.36.0 theorems including polarDim_complement_sum, orthDiagDot_eq_diff_sq, and secantPairs_step (ALL_ZERO_BAD)
