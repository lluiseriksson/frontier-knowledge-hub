# Ridout's Theorem for pi (`arXiv:2612.11441`)

- **Cycle:** `#1812` | **Contrib:** `#18323` | **Sweep:** `#19819`
- **Opportunity ID:** `OPP-2026-12-08-19849`
- **Domain:** `Diophantine Approximation & Transcendence (math.NT)`
- **Python Verifier (`-W error`):** [`verify_ridout_theorem_for_pi.py`](./verify_ridout_theorem_for_pi.py) — `CHECKS=63`, `OVERALL: ALL PASS`, `CERT_SHA256=e16ba19f466f5d974ea4a430a54eec2c7841dfefaeb53cc72ec1bf304424a5d9`
- **Lean 4.36.0 Module:** [`lean/RidoutTheoremForPi.lean`](./lean/RidoutTheoremForPi.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves p-adic Ridout inequality |pi - p/q| > s_P(|p|) s_D(q) q^{-(2+eps)} for pi and fifteen-block digit template obstructions with >= 3 distinct block values.

- Verified exact Q Machin-bracketed convergents of pi = [3; 7, 15, 1, 292, ...], unimodular determinant |p_j q_{j+1} - p_{j+1} q_j| = 1, P-part bounds, and 15-block template richness
- Formalized 20 Init-only Lean 4.36.0 theorems for strictly growing continued-fraction denominators, Milu convergent unimodularity, and fifteen-block monotonicity (ALL_ZERO_BAD)
