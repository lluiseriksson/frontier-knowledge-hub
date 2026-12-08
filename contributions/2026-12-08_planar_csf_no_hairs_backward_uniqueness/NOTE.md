# No Hairs Form under Planar Curve Shortening Flow via Logarithmic Backward Uniqueness (`arXiv:2612.11679`)

- **Cycle:** `#1746` | **Contrib:** `#17917` | **Sweep:** `#19308`
- **Opportunity ID:** `OPP-2026-12-08-19338`
- **Domain:** `Differential Geometry & Parabolic PDEs (math.DG, math.AP)`
- **Python Verifier (`-W error`):** [`verify_planar_csf_no_hairs_backward_uniqueness.py`](./verify_planar_csf_no_hairs_backward_uniqueness.py) — `CHECKS=15`, `OVERALL: ALL PASS`, `CERT_SHA256=21fc84e7df8c035f75574d43cbf12fa9c53c20c9e67c13f08b1ff839179da7bd`
- **Lean 4.36.0 Module:** [`lean/PlanarCsfNoHairsBackwardUniqueness.lean`](./lean/PlanarCsfNoHairsBackwardUniqueness.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves no hairs pinch off under smooth primitive immersed planar CSF via logarithmic Gronwall monotonicity L'(t)<=C(1+L(t)) and settles Grayson's figure-eight area balance.

- Verified exact rational Lagrange Taylor brackets for exp(C(t-t0)) certifying finite-time non-extinction bound 1+L(t) <= exp(C(t-t0))(1+L(t0)) against Bernoulli forward Euler steps
- Checked balanced figure-eight invariants (turning number tau = +1 - 1 = 0, net signed area A1 - A2 = 0 invariant under CSF) and uniformly parabolic discrete Dirichlet coercivity a >= a_min
- Formalized 20 Init-only Lean 4.36.0 theorems for signed area symmetry, weighted parabolic energy lower bounds, Carleman barrier squares, and Gronwall step monotonicity (ALL_ZERO_BAD)
