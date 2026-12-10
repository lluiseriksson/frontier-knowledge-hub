# Blow-up criteria in anisotropic Lebesgue spaces for the three-dimensional incompressible Navier--Stokes--Landau--Lifshitz system with Dzyaloshinskii--Moriya interaction and V-flow (`arXiv:2612.09662`)

- **Cycle:** `#2862` | **Contrib:** `#23252` | **Sweep:** `#25763`
- **Opportunity ID:** `OPP-2026-12-10-25668`
- **Domain:** `Analysis of PDEs, Anisotropic Navier-Stokes-Landau-Lifshitz Blow-up (math.AP)`
- **Python Verifier (`-W error`):** [`verify_nsll_anisotropic_blowup.py`](./verify_nsll_anisotropic_blowup.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e7c813fd4c985a0867b03737f75aa75659a1f1d79701e885e1a4f00263c9e075`
- **Lean 4.36.0 Module:** [`AnisotropicNSLLBlowup.lean`](./AnisotropicNSLLBlowup.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies anisotropic scaling hyperplanes for P (kappa=8/5 at (3,4,6)), grad P (kappa=24/23 at (2,3,4)), d3 P endpoint gamma=alpha=3/k, and GN/Besov interpolation weights.

- Verified 3 exact-Q suites covering P, grad P, and d3 P anisotropic scaling equations, endpoint gamma=alpha=3/k identity, and Gagliardo-Nirenberg theta=2/3
- Formalized 20 Init-only Lean 4.36.0 theorems including anisotropic_p_346_exact, grad_p_aniso_exact_234, and besov_interp_weight_sum (ALL_ZERO_BAD)
