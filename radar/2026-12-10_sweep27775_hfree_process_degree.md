# Sweep #27775 — The Maximum Degree of H-Free Process (`arXiv:2612.09053`, Cycle #3094)

- **Date:** 2026-12-10
- **Paper:** *The Maximum Degree of H-Free Process*, `arXiv:2612.09053` (`Combinatorics (math.CO)`)
- **Contribution:** [#24984 — `contributions/2026-12-10_hfree_process_degree/NOTE.md`](../contributions/2026-12-10_hfree_process_degree/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27680` | **Verifier SHA-256:** `9152afa618b140a068bc52028b6e74588b3c33dc3309376aeb399189b8094f5e`
- **Verification:** **CLEAN PASS** — `python -W error verify_hfree_process_degree.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HFreeProcessDegree.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q random-graph-process suites confirming 1 - (v-2)/(e-1) degree exponents, K_3 subset maximization for kappa = 1/2, and surplus parameter bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including two_density_deg_exp_cleared, trajectory_kappa_bound_subset, and strictly_two_balanced_k4_lt_k5 (ALL_ZERO_BAD)
