# Sweep #19819 — Ridout's Theorem for pi (`arXiv:2612.11441`, Cycle #1812)

- **Date:** 2026-12-08
- **Paper:** *Ridout's Theorem for pi*, `arXiv:2612.11441` (`Diophantine Approximation & Transcendence (math.NT)`)
- **Contribution:** [#18323 — `contributions/2026-12-08_ridout_theorem_for_pi/NOTE.md`](../contributions/2026-12-08_ridout_theorem_for_pi/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19849` | **Verifier SHA-256:** `e16ba19f466f5d974ea4a430a54eec2c7841dfefaeb53cc72ec1bf304424a5d9`
- **Verification:** **CLEAN PASS** — `python -W error verify_ridout_theorem_for_pi.py` -> `CHECKS=63`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RidoutTheoremForPi.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q Machin-bracketed convergents of pi = [3; 7, 15, 1, 292, ...], unimodular determinant |p_j q_{j+1} - p_{j+1} q_j| = 1, P-part bounds, and 15-block template richness
- Formalized 20 Init-only Lean 4.36.0 theorems for strictly growing continued-fraction denominators, Milu convergent unimodularity, and fifteen-block monotonicity (ALL_ZERO_BAD)
