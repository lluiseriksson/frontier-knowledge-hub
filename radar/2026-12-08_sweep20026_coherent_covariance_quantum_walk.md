# Sweep #20026 — Coherent covariance-scaled quantum random walks on an adaptive mesh (`arXiv:2612.11699`, Cycle #2019)

- **Date:** 2026-12-08
- **Paper:** *Coherent covariance-scaled quantum random walks on an adaptive mesh*, `arXiv:2612.11699` (`Quantum Monte Carlo & Adaptive Random Walks (quant-ph)`)
- **Contribution:** [#18530 — `contributions/2026-12-08_coherent_covariance_quantum_walk/NOTE.md`](../contributions/2026-12-08_coherent_covariance_quantum_walk/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20056` | **Verifier SHA-256:** `a748ebf7106e8f54a56ee692680827bf797179b1659d777476f0945a087bf2aa`
- **Verification:** **CLEAN PASS** — `python -W error verify_coherent_covariance_quantum_walk.py` -> `CHECKS=22`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CoherentCovarianceQuantumWalk.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 22 exact-Q sample covariance vs pairwise-difference matrix identities, pair-sum ternary coin moments, single-pair variance matching, and mod-2^b unitaries
- Formalized 20 Init-only Lean 4.36.0 theorems including lagrange_cov_two_diag, ternary_coin_zero_mean, and history_telescoping_diff (ALL_ZERO_BAD)
