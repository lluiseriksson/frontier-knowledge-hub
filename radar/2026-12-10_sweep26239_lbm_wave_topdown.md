# Sweep #26239 — Top-down construction of lattice Boltzmann schemes for partial differential equations of second order: derivation, analysis and comparison of wave-equation schemes (`arXiv:2612.09582`, Cycle #2893)

- **Date:** 2026-12-10
- **Paper:** *Top-down construction of lattice Boltzmann schemes for partial differential equations of second order: derivation, analysis and comparison of wave-equation schemes*, `arXiv:2612.09582` (`Numerical Analysis & Lattice Boltzmann PDEs (math.NA)`)
- **Contribution:** [#23658 — `contributions/2026-12-10_lbm_wave_topdown/NOTE.md`](../contributions/2026-12-10_lbm_wave_topdown/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26144` | **Verifier SHA-256:** `408cd776ff8512f3d323ca790496230d50ab4e162c2b1e9ff935bc390695e8e7`
- **Verification:** **CLEAN PASS** — `python -W error verify_lbm_wave_topdown.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LBMWaveTopDown.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering collision non-expansiveness for 0 <= omega <= 2, D1Q3 M_3=M_1/M_4=M_2 aliasing, and exact D2Q9/D3Q19/D3Q27 weights
- Formalized 20 Init-only Lean 4.36.0 theorems including collision_step_contraction, nonexpansive_factor_identity, and d3q27_standard_third_isotropy (ALL_ZERO_BAD)
