# Sweep #20668 — Outage Analysis of Multiuser FAS--NOMA With Spatially Correlated Ports and Practical Impairments (`arXiv:2612.11245`, Cycle #2216)

- **Date:** 2026-12-08
- **Paper:** *Outage Analysis of Multiuser FAS--NOMA With Spatially Correlated Ports and Practical Impairments*, `arXiv:2612.11245` (`Fluid Antenna Systems & Multiuser NOMA Outage (eess.SP)`)
- **Contribution:** [#18882 — `contributions/2026-12-08_fas_noma_superposition_power_alloc/NOTE.md`](../contributions/2026-12-08_fas_noma_superposition_power_alloc/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20698` | **Verifier SHA-256:** `979802bdba170c4f9ea9d879d593cbbcb2daf8b708cd889e174c99c774c0592e`
- **Verification:** **CLEAN PASS** — `python -W error verify_fas_noma_superposition_power_alloc.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FasNomaSuperpositionPowerAlloc.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q FAS-NOMA user power budgets and fluid-port coordinate pairs confirming SIC residual ordering and distance symmetry
- Formalized 20 Init-only Lean 4.36.0 theorems including txSum_unit_budget, sicRem_conserved, and portDistSq_symm (ALL_ZERO_BAD)
