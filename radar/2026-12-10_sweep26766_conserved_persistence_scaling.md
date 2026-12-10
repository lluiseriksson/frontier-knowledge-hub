# Sweep #26766 — Dynamical scaling for the spacial distribution of persistent sites for conserved dynamics in one dimension (`arXiv:2612.09380`, Cycle #2975)

- **Date:** 2026-12-10
- **Paper:** *Dynamical scaling for the spacial distribution of persistent sites for conserved dynamics in one dimension*, `arXiv:2612.09380` (`Statistical Mechanics & Persistence Scaling (cond-mat.stat-mech)`)
- **Contribution:** [#24120 — `contributions/2026-12-10_conserved_persistence_scaling/NOTE.md`](../contributions/2026-12-10_conserved_persistence_scaling/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26671` | **Verifier SHA-256:** `404851ca315ffb354c90a35668be5622327a88e917266a09174abd2c6e37f5e5`
- **Verification:** **CLEAN PASS** — `python -W error verify_conserved_persistence.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ConservedPersistenceScaling.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering cyclic binary persistence correlators C(r) == C(N-r), alpha = z*theta scaling ratios, and Kawasaki swap conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including persistent_indicator_sq, kawasaki_swap_conserves_sum, and scaling_exponent_azt (ALL_ZERO_BAD)
