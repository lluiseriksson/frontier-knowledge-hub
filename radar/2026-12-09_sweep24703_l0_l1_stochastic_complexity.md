# Sweep #24703 — Descending Everest, Part IV: Oracle Complexity of Convex Stochastic Optimization under (L0,L1)-Smoothness (`arXiv:2612.10111`, Cycle #2692)

- **Date:** 2026-12-09
- **Paper:** *Descending Everest, Part IV: Oracle Complexity of Convex Stochastic Optimization under (L0,L1)-Smoothness*, `arXiv:2612.10111` (`Optimization and Control, (L0,L1)-Smoothness & Heavy-Tail Convex Optimization (math.OC)`)
- **Contribution:** [#22297 — `contributions/2026-12-09_l0_l1_stochastic_complexity/NOTE.md`](../contributions/2026-12-09_l0_l1_stochastic_complexity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24608` | **Verifier SHA-256:** `7703af0185c9bde8dd903955c90e11005a864d337a5d7bdd298a89c6b9cbdc22`
- **Verification:** **CLEAN PASS** — `python -W error verify_l0_l1_stochastic_complexity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true L0L1StochasticComplexity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q heavy-tail conjugate bounds (p=2,3,4) and (L0,L1) oracle second-moment envelope sigma^2 + 10*L0*Delta + 25*L1^2*Delta^2
- Formalized 20 Init-only Lean 4.36.0 theorems including heavy_tail_p2_bound, l0_l1_variance_ge_sigma_sq, and clipped_gradient_le_norm (ALL_ZERO_BAD)
