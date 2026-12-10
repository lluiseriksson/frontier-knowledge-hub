# Top-down construction of lattice Boltzmann schemes for partial differential equations of second order: derivation, analysis and comparison of wave-equation schemes (`arXiv:2612.09582`)

- **Cycle:** `#2893` | **Contrib:** `#23658` | **Sweep:** `#26239`
- **Opportunity ID:** `OPP-2026-12-10-26144`
- **Domain:** `Numerical Analysis & Lattice Boltzmann PDEs (math.NA)`
- **Python Verifier (`-W error`):** [`verify_lbm_wave_topdown.py`](./verify_lbm_wave_topdown.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=408cd776ff8512f3d323ca790496230d50ab4e162c2b1e9ff935bc390695e8e7`
- **Lean 4.36.0 Module:** [`LBMWaveTopDown.lean`](./LBMWaveTopDown.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies L^2_w orthogonal collision contraction ||f + omega(Pf - f)||_w^2 = ||Pf||_w^2 + (1 - omega)^2 ||(I - P)f||_w^2, D1Q3 moment aliasing & theta(1 - theta)/12 dispersion, and D2Q9/D3Q19/D3Q27 fourth-order isotropy weights Q = theta/3.

- Verified 3 exact-Q suites covering collision non-expansiveness for 0 <= omega <= 2, D1Q3 M_3=M_1/M_4=M_2 aliasing, and exact D2Q9/D3Q19/D3Q27 weights
- Formalized 20 Init-only Lean 4.36.0 theorems including collision_step_contraction, nonexpansive_factor_identity, and d3q27_standard_third_isotropy (ALL_ZERO_BAD)
