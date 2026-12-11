# Line-shaped heater reduces the dimensionality of heat flow (`arXiv:2612.15416`)

- **Cycle:** `#3426` | **Contrib:** `#26796` | **Sweep:** `#29887`
- **Opportunity ID:** `OPP-2026-12-11-29792`
- **Domain:** `Materials Science (cond-mat.mtrl-sci)`
- **Python Verifier (`-W error`):** [`verify_line_heater_dimensional_heat_flow.py`](./verify_line_heater_dimensional_heat_flow.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0a16ed591f3bffec0260c08fd843eaf52151dadd3fc06d53fc36512b799cdcd3`
- **Lean 4.36.0 Module:** [`LineHeaterDimensionalHeatFlow.lean`](./LineHeaterDimensionalHeatFlow.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 1D BO-FDTR Wolf slope diffusivity recovery D_A = D_phi = omega/(2*slope^2) (eq:Eq2_1_3), <5% line-vs-point agreement on 2 um Si membrane with L >= 10*mu / 4*mu design rule, and 1D vs 2D/3D geometric spreading attenuation ordering.

- Verified 3 exact-Q thermoreflectance suites confirming amplitude-phase diffusivity equivalence, <5% membrane agreement & minimum length rules, and 1D/2D/3D spreading bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including phase_min_length_exceeds_amp, dimensionality_spreading_order_sq, and free_constant_offset_invariant (ALL_ZERO_BAD)
