# Sweep #29887 — Line-shaped heater reduces the dimensionality of heat flow (`arXiv:2612.15416`, Cycle #3426)

- **Date:** 2026-12-11
- **Paper:** *Line-shaped heater reduces the dimensionality of heat flow*, `arXiv:2612.15416` (`Materials Science (cond-mat.mtrl-sci)`)
- **Contribution:** [#26796 — `contributions/2026-12-10_line_heater_dimensional_heat_flow/NOTE.md`](../contributions/2026-12-10_line_heater_dimensional_heat_flow/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-29792` | **Verifier SHA-256:** `0a16ed591f3bffec0260c08fd843eaf52151dadd3fc06d53fc36512b799cdcd3`
- **Verification:** **CLEAN PASS** — `python -W error verify_line_heater_dimensional_heat_flow.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LineHeaterDimensionalHeatFlow.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q thermoreflectance suites confirming amplitude-phase diffusivity equivalence, <5% membrane agreement & minimum length rules, and 1D/2D/3D spreading bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including phase_min_length_exceeds_amp, dimensionality_spreading_order_sq, and free_constant_offset_invariant (ALL_ZERO_BAD)
