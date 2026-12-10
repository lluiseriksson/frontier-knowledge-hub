# Sweep #27275 — Goal-Directed Monocular Navigation for a Micro-Aerial Vehicle in Unknown Indoor Clutter (`arXiv:2612.09237`, Cycle #3039)

- **Date:** 2026-12-10
- **Paper:** *Goal-Directed Monocular Navigation for a Micro-Aerial Vehicle in Unknown Indoor Clutter*, `arXiv:2612.09237` (`Robotics, Computer Vision & Control (cs.RO; cs.CV; eess.SY)`)
- **Contribution:** [#24554 — `contributions/2026-12-10_mav_monocular_nav/NOTE.md`](../contributions/2026-12-10_mav_monocular_nav/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27180` | **Verifier SHA-256:** `4f829a0d062cb349cd62e5fd2fbe2af5918f094a1526fd3ac5753f294b700788`
- **Verification:** **CLEAN PASS** — `python -W error verify_mav_monocular.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MAVMonocularNav.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q kinematic suites covering SO(2) Weierstrass orthogonality, quadratic uncertainty calibration, and convex Euler velocity lag
- Formalized 20 Init-only Lean 4.36.0 theorems including so2_rational_norm_cleared, weierstrass_so2_unit, and velocity_lag_convex_upper (ALL_ZERO_BAD)
