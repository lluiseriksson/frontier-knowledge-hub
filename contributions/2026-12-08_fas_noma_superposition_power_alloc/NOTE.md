# Outage Analysis of Multiuser FAS--NOMA With Spatially Correlated Ports and Practical Impairments (`arXiv:2612.11245`)

- **Cycle:** `#2216` | **Contrib:** `#18882` | **Sweep:** `#20668`
- **Opportunity ID:** `OPP-2026-12-08-20698`
- **Domain:** `Fluid Antenna Systems & Multiuser NOMA Outage (eess.SP)`
- **Python Verifier (`-W error`):** [`verify_fas_noma_superposition_power_alloc.py`](./verify_fas_noma_superposition_power_alloc.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=979802bdba170c4f9ea9d879d593cbbcb2daf8b708cd889e174c99c774c0592e`
- **Lean 4.36.0 Module:** [`lean/FasNomaSuperpositionPowerAlloc.lean`](./lean/FasNomaSuperpositionPowerAlloc.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies multiuser NOMA superposition power conservation sum a_k P = P, SIC residual decay, and fluid-antenna port distance symmetry.

- Verified 3 exact-Q FAS-NOMA user power budgets and fluid-port coordinate pairs confirming SIC residual ordering and distance symmetry
- Formalized 20 Init-only Lean 4.36.0 theorems including txSum_unit_budget, sicRem_conserved, and portDistSq_symm (ALL_ZERO_BAD)
