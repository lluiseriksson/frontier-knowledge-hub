# Sweep #587 — Polyharmonic Yamabe Delaunay Solutions: Constructive Lean 4 GJMS Cylindrical Symbol Self-Adjoint Pairing, Critical Scaling & Linearized Bifurcation (`arXiv:2612.02331`)

- **Date (UTC):** 2026-12-03T02:44:34Z
- **Original author(s):** Tobias Koenig ([arXiv:2612.02331](https://arxiv.org/abs/2612.02331))
- **Contribution:** `contributions/2026-12-03_polyharmonic-yamabe-delaunay-gjms-symbol-and-bifurcation-lean` (#571)
- **Verification:** Python `0/0/0` (`dee06770cf7fb273`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **GJMS Cylindrical Symbol Self-Adjoint Pairing & Linearized Bifurcation (Lean 4 `4/4`, `0 Classical.choice`):** proves Emden-Fowler scaling monotonicity, drift-canceling `(j, k-1-j)` GJMS factor pairing, exact `k=1` bifurcation `omega^2 = n-2`, and strict `omega^2`-monotonicity with negative zero mode.
  - **Symbolic GJMS Polynomial & Bifurcation Audit (`0/0/0`):** verifies exact polynomial equivalence across 72 `(n,k)` pairs plus 112 scaling checks and 55 linearized sweeps.
