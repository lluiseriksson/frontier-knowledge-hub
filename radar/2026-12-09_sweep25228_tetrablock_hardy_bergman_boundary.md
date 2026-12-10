# Sweep #25228 — Boundary geometry, Hardy spaces and Bergman kernels on 7D tetrablock (`arXiv:2612.09933`, Cycle #2772)

- **Date:** 2026-12-09
- **Paper:** *Boundary geometry, Hardy spaces and Bergman kernels on 7D tetrablock*, `arXiv:2612.09933` (`Function Theory & Complex Analysis, 7D Tetrablock Hardy/Bergman Spaces (math.CV, math.FA)`)
- **Contribution:** [#22792 — `contributions/2026-12-09_tetrablock_hardy_bergman_boundary/NOTE.md`](../contributions/2026-12-09_tetrablock_hardy_bergman_boundary/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25133` | **Verifier SHA-256:** `44cc972a72e2a2370af1168fbe8b0c7a3edbb62e7f8db65d8389146a648aff4b`
- **Verification:** **CLEAN PASS** — `python -W error verify_tetrablock_hardy_bergman.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TetrablockHardyBergman.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q[i] suites covering torus reflection P = t u v Q^*, Szego variety |Q|^2 = |P|^2 = 92681/61200, and Bergman kernel diagonal k(z,z) = 741/400 > 1
- Formalized 20 Init-only Lean 4.36.0 theorems including cNorm2_mul, cNorm2_unit_reflection_involutive, and torus_P_norm_eq_Q_norm (ALL_ZERO_BAD)
