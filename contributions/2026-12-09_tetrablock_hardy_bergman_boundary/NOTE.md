# Boundary geometry, Hardy spaces and Bergman kernels on 7D tetrablock (`arXiv:2612.09933`)

- **Cycle:** `#2772` | **Contrib:** `#22792` | **Sweep:** `#25228`
- **Opportunity ID:** `OPP-2026-12-09-25133`
- **Domain:** `Function Theory & Complex Analysis, 7D Tetrablock Hardy/Bergman Spaces (math.CV, math.FA)`
- **Python Verifier (`-W error`):** [`verify_tetrablock_hardy_bergman.py`](./verify_tetrablock_hardy_bergman.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=44cc972a72e2a2370af1168fbe8b0c7a3edbb62e7f8db65d8389146a648aff4b`
- **Lean 4.36.0 Module:** [`lean/TetrablockHardyBergman.lean`](./lean/TetrablockHardyBergman.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies torus reflection P = t*u*v*conj(Q) ([-16678/15225, 124093/121800]), Szego variety norm-square balance (92681/61200), and Bergman diagonal (741/400).

- Verified 3 exact-Q[i] suites covering torus reflection P = t u v Q^*, Szego variety |Q|^2 = |P|^2 = 92681/61200, and Bergman kernel diagonal k(z,z) = 741/400 > 1
- Formalized 20 Init-only Lean 4.36.0 theorems including cNorm2_mul, cNorm2_unit_reflection_involutive, and torus_P_norm_eq_Q_norm (ALL_ZERO_BAD)
