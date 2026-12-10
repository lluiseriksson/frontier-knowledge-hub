# Geometric Propulsion of a Quantum-Controlled Scallop (`arXiv:2612.08688`)

- **Cycle:** `#3237` | **Contrib:** `#25492` | **Sweep:** `#28363`
- **Opportunity ID:** `OPP-2026-12-10-28268`
- **Domain:** `Statistical Mechanics / Soft Condensed Matter (cond-mat.stat-mech; cond-mat.soft)`
- **Python Verifier (`-W error`):** [`verify_quantum_scallop_propulsion.py`](./verify_quantum_scallop_propulsion.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b6c6b6364246c630c71f7565242ed6eab39db2c011c98f276c1ab3ee1543d233`
- **Lean 4.36.0 Module:** [`QuantumScallopPropulsion.lean`](./QuantumScallopPropulsion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies discrete Stokes mechanical curvature loop identity Delta X = 3 eq:F_mech/eq:deltaX_core, force-free drag balance G = zeta_{Xx}/zeta_{XX} eq:G_general, and Zwanzig harmonic bath nonnegativity eq:generalized_zwanzig_bath.

- Verified 3 exact-Q geometric-swimming suites confirming exact Stokes loop=area curvature Delta X = 3, zero drag residual, and Zwanzig bath shift H = 1 >= 0
- Formalized 20 Init-only Lean 4.36.0 theorems including loop_circulation_equals_curvature_area, scallop_theorem_zero_curvature_zero_net, and zwanzig_bath_mode_nonneg (ALL_ZERO_BAD)
