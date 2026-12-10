# Sweep #26256 — Some problems on (0,1)-matrices with restricted permanental minors (`arXiv:2612.09549`, Cycle #2910)

- **Date:** 2026-12-10
- **Paper:** *Some problems on (0,1)-matrices with restricted permanental minors*, `arXiv:2612.09549` (`Combinatorial Matrix Theory (math.CO)`)
- **Contribution:** [#23675 — `contributions/2026-12-10_permanental_minors_binary/NOTE.md`](../contributions/2026-12-10_permanental_minors_binary/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26161` | **Verifier SHA-256:** `92e64fdfe2a3f600494e1c0fc14e370db5a4743c5e5c5c1d57ab94ef11aef7cb`
- **Verification:** **CLEAN PASS** — `python -W error verify_permanental_minors.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PermanentalMinorsBinary.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact permanent-permutation suites covering 5x5 contracted J_4 minors {6, 18}, cyclic m=3..5 doubly stochastic equality, and exact DAG minor enumeration
- Formalized 20 Init-only Lean 4.36.0 theorems including hm_quadratic_lower_le_sq_cleared, dag_path_step_identity, and bapat_minor_ge_perm (ALL_ZERO_BAD)
