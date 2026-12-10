# Sweep #28363 — Geometric Propulsion of a Quantum-Controlled Scallop (`arXiv:2612.08688`, Cycle #3237)

- **Date:** 2026-12-10
- **Paper:** *Geometric Propulsion of a Quantum-Controlled Scallop*, `arXiv:2612.08688` (`Statistical Mechanics / Soft Condensed Matter (cond-mat.stat-mech; cond-mat.soft)`)
- **Contribution:** [#25492 — `contributions/2026-12-10_quantum_scallop_propulsion/NOTE.md`](../contributions/2026-12-10_quantum_scallop_propulsion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28268` | **Verifier SHA-256:** `b6c6b6364246c630c71f7565242ed6eab39db2c011c98f276c1ab3ee1543d233`
- **Verification:** **CLEAN PASS** — `python -W error verify_quantum_scallop_propulsion.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuantumScallopPropulsion.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q geometric-swimming suites confirming exact Stokes loop=area curvature Delta X = 3, zero drag residual, and Zwanzig bath shift H = 1 >= 0
- Formalized 20 Init-only Lean 4.36.0 theorems including loop_circulation_equals_curvature_area, scallop_theorem_zero_curvature_zero_net, and zwanzig_bath_mode_nonneg (ALL_ZERO_BAD)
