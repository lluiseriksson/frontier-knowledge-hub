# Schur Stability of Gegenbauer Turan Expressions (`arXiv:2612.09362`)

- **Cycle:** `#2980` | **Contrib:** `#24125` | **Sweep:** `#26771`
- **Opportunity ID:** `OPP-2026-12-10-26676`
- **Domain:** `Complex Variables & Combinatorics (math.CV; math.CA; math.CO)`
- **Python Verifier (`-W error`):** [`verify_gegenbauer_turan.py`](./verify_gegenbauer_turan.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=889759947dcdf1c779669f355724ba2a16967c1529f388ca352f7b93674c4360`
- **Lean 4.36.0 Module:** [`GegenbauerTuranSchur.lean`](./GegenbauerTuranSchur.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Gegenbauer polynomial recurrence Gegen+poly+rec for C_0..C_6, parity C_k(-z) = (-1)^k C_k(z), minimal Turan identity C_1^2 - C_0 C_2 = lam*(1 + 2*(lam-1)*z^2) eq:minimal, thm:main vs thm:reverse sign flip, and partition dominance cor:dominance.

- Verified 3 exact-Q suites covering C_0..C_6 recurrence/parity, Turan determinant positivity for lam >= 3/2 vs negativity for lam <= 1/2, and partition dominance
- Formalized 20 Init-only Lean 4.36.0 theorems including minimal_turan_identity, turan_nonneg_when_lam_ge_one, and turan_coeff_monotone_z_sq (ALL_ZERO_BAD)
