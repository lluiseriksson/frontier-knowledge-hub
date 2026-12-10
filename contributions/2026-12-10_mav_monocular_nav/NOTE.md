# Goal-Directed Monocular Navigation for a Micro-Aerial Vehicle in Unknown Indoor Clutter (`arXiv:2612.09237`)

- **Cycle:** `#3039` | **Contrib:** `#24554` | **Sweep:** `#27275`
- **Opportunity ID:** `OPP-2026-12-10-27180`
- **Domain:** `Robotics, Computer Vision & Control (cs.RO; cs.CV; eess.SY)`
- **Python Verifier (`-W error`):** [`verify_mav_monocular.py`](./verify_mav_monocular.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4f829a0d062cb349cd62e5fd2fbe2af5918f094a1526fd3ac5753f294b700788`
- **Lean 4.36.0 Module:** [`MAVMonocularNav.lean`](./MAVMonocularNav.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact rational SO(2) Weierstrass rotation orthogonality R(-t)*R(t) = I_2 and velocity norm invariance eq:action / eq:memprop, quadratic depth uncertainty growth sigma_0 + kappa*z^2 eq:sigma, and convex Euler lag velocity envelope eq:lag.

- Verified 3 exact-Q kinematic suites covering SO(2) Weierstrass orthogonality, quadratic uncertainty calibration, and convex Euler velocity lag
- Formalized 20 Init-only Lean 4.36.0 theorems including so2_rational_norm_cleared, weierstrass_so2_unit, and velocity_lag_convex_upper (ALL_ZERO_BAD)
