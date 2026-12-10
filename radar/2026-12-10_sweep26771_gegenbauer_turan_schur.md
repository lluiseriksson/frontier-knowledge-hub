# Sweep #26771 — Schur Stability of Gegenbauer Turan Expressions (`arXiv:2612.09362`, Cycle #2980)

- **Date:** 2026-12-10
- **Paper:** *Schur Stability of Gegenbauer Turan Expressions*, `arXiv:2612.09362` (`Complex Variables & Combinatorics (math.CV; math.CA; math.CO)`)
- **Contribution:** [#24125 — `contributions/2026-12-10_gegenbauer_turan_schur/NOTE.md`](../contributions/2026-12-10_gegenbauer_turan_schur/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26676` | **Verifier SHA-256:** `889759947dcdf1c779669f355724ba2a16967c1529f388ca352f7b93674c4360`
- **Verification:** **CLEAN PASS** — `python -W error verify_gegenbauer_turan.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GegenbauerTuranSchur.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering C_0..C_6 recurrence/parity, Turan determinant positivity for lam >= 3/2 vs negativity for lam <= 1/2, and partition dominance
- Formalized 20 Init-only Lean 4.36.0 theorems including minimal_turan_identity, turan_nonneg_when_lam_ge_one, and turan_coeff_monotone_z_sq (ALL_ZERO_BAD)
