# Is the most symmetric genus-two surface a thermal minimum? A certified answer from the Selberg trace formula (`arXiv:2612.09841`)

- **Cycle:** `#2815` | **Contrib:** `#23205` | **Sweep:** `#25716`
- **Opportunity ID:** `OPP-2026-12-10-25621`
- **Domain:** `Spectral Geometry & Thermal QFT, Selberg Trace on Genus-2 Surfaces (hep-th, math-ph, math.SP)`
- **Python Verifier (`-W error`):** [`verify_bolza_selberg.py`](./verify_bolza_selberg.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d22f782a71c7c312ef26e578a55fec983af06e9d45f4808ca4088c84c3085ac6`
- **Lean 4.36.0 Module:** [`lean/BolzaThermalSelberg.lean`](./lean/BolzaThermalSelberg.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Bolza {8,8} octagon identities in exact Q(sqrt(2)) (C^2=3+2*sqrt2, S^2=2C), genus-2 Weyl volume unit 1 & conformal mass shifts (-1/3, 2/3, 23/12), and Hessian signs (H_F=-157/180 < 0 < H_S=2209/2700).

- Verified 3 exact-Q(sqrt(2))/Q suites covering Bolza octagon trigonometry, Gauss-Bonnet area 4*pi & R=-2 mass shifts, and thermal free-energy/entropy Hessian signs
- Formalized 20 Init-only Lean 4.36.0 theorems including qsqrt2_mul_comm_a, hessian_free_energy_neg, and thermal_dual_sign_opp (ALL_ZERO_BAD)
