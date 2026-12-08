# Sweep #21153 — Physics-guided inverse design of integrated photonic equalisers (`arXiv:2612.11161`, Cycle #2256)

- **Date:** 2026-12-08
- **Paper:** *Physics-guided inverse design of integrated photonic equalisers*, `arXiv:2612.11161` (`Integrated Photonics & Rank-1 Quadratic Readout (physics.optics)`)
- **Contribution:** [#19192 — `contributions/2026-12-08_photonic_equaliser_rank_one_kernel/NOTE.md`](../contributions/2026-12-08_photonic_equaliser_rank_one_kernel/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21183` | **Verifier SHA-256:** `5830a41f1f28d0f33f0b21b9bb9e1076f244b571580fda818685abdc68a4125b`
- **Verification:** **CLEAN PASS** — `python -W error verify_photonic_equaliser_rank_one_kernel.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PhotonicEqualiserRankOneKernel.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q complex optical field vectors confirming rank-1 photodiode readout energy and destructive/constructive nulling
- Formalized 20 Init-only Lean 4.36.0 theorems including pdPower_eq_pdInterf, pdPower_global_phase_i, and pdPower_constructive (ALL_ZERO_BAD)
