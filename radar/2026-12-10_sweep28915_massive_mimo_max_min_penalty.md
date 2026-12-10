# Sweep #28915 — The Price of Max--Min Fairness in Massive MIMO: An Exact Penalty Identity and a Universal Large-Array Constant (`arXiv:2612.08341`, Cycle #3344)

- **Date:** 2026-12-10
- **Paper:** *The Price of Max--Min Fairness in Massive MIMO: An Exact Penalty Identity and a Universal Large-Array Constant*, `arXiv:2612.08341` (`Information Theory / Signal Processing (cs.IT; eess.SP)`)
- **Contribution:** [#25929 — `contributions/2026-12-10_massive_mimo_max_min_penalty/NOTE.md`](../contributions/2026-12-10_massive_mimo_max_min_penalty/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28820` | **Verifier SHA-256:** `85aa3c50755f98a5f3fc237a655d6df780a66489e791cdd8502e6f6b5691fc07`
- **Verification:** **CLEAN PASS** — `python -W error verify_massive_mimo_max_min_penalty.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MassiveMimoMaxMinPenalty.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q massive-MIMO info-theory suites confirming water-filling active condition, AM/GM penalty ratio 25/16, and exact Rayleigh covariance laws
- Formalized 20 Init-only Lean 4.36.0 theorems including am_gm_two_users_sq, zf_dof_excess_pos, and variance_denom_pos (ALL_ZERO_BAD)
