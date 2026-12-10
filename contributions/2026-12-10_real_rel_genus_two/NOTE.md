# Orbit Closures and Invariant Measures for the Real {Rel} Flow in Genus Two (`arXiv:2612.09559`)

- **Cycle:** `#2907` | **Contrib:** `#23672` | **Sweep:** `#26253`
- **Opportunity ID:** `OPP-2026-12-10-26158`
- **Domain:** `Dynamical Systems & Teichmuller Dynamics (math.DS)`
- **Python Verifier (`-W error`):** [`verify_real_rel_genus2.py`](./verify_real_rel_genus2.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5ce901e236272a22610e889a627a4af612caacb27175c237fe63baadfe91aa2b`
- **Lean 4.36.0 Module:** [`RealRelGenusTwo.lean`](./RealRelGenusTwo.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies continued-fraction lattice renormalizations eq:coor_norma with |det| = 1, upper-triangular SL_2(R) torus normalizations lem:change_coordinates, and balanced signed foliation cocycles lem:balT_decomposition.

- Verified 3 exact-Q suites covering Fibonacci convergent determinants +/- 1, upper-triangular parabolic torus shear, and balanced signed cocycle splitting
- Formalized 20 Init-only Lean 4.36.0 theorems including cf_step_det_neg_flip, upper_tri_sl2_det_one, and balanced_cocycle_zero_period (ALL_ZERO_BAD)
