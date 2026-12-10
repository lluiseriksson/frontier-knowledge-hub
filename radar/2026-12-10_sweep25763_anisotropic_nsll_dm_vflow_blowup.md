# Sweep #25763 — Blow-up criteria in anisotropic Lebesgue spaces for the three-dimensional incompressible Navier--Stokes--Landau--Lifshitz system with Dzyaloshinskii--Moriya interaction and V-flow (`arXiv:2612.09662`, Cycle #2862)

- **Date:** 2026-12-10
- **Paper:** *Blow-up criteria in anisotropic Lebesgue spaces for the three-dimensional incompressible Navier--Stokes--Landau--Lifshitz system with Dzyaloshinskii--Moriya interaction and V-flow*, `arXiv:2612.09662` (`Analysis of PDEs, Anisotropic Navier-Stokes-Landau-Lifshitz Blow-up (math.AP)`)
- **Contribution:** [#23252 — `contributions/2026-12-10_anisotropic_nsll_dm_vflow_blowup/NOTE.md`](../contributions/2026-12-10_anisotropic_nsll_dm_vflow_blowup/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25668` | **Verifier SHA-256:** `e7c813fd4c985a0867b03737f75aa75659a1f1d79701e885e1a4f00263c9e075`
- **Verification:** **CLEAN PASS** — `python -W error verify_nsll_anisotropic_blowup.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AnisotropicNSLLBlowup.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering P, grad P, and d3 P anisotropic scaling equations, endpoint gamma=alpha=3/k identity, and Gagliardo-Nirenberg theta=2/3
- Formalized 20 Init-only Lean 4.36.0 theorems including anisotropic_p_346_exact, grad_p_aniso_exact_234, and besov_interp_weight_sum (ALL_ZERO_BAD)
