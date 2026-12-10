# Sweep #28376 — Base-Preserving Boundary Calibration for LLM-Enhanced Sequential Recommendation (`arXiv:2612.08653`, Cycle #3250)

- **Date:** 2026-12-10
- **Paper:** *Base-Preserving Boundary Calibration for LLM-Enhanced Sequential Recommendation*, `arXiv:2612.08653` (`Information Retrieval (cs.IR)`)
- **Contribution:** [#25505 — `contributions/2026-12-10_bpbc_boundary_calibration/NOTE.md`](../contributions/2026-12-10_bpbc_boundary_calibration/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28281` | **Verifier SHA-256:** `e1419e16e0d9628267d67acbe7821c4a1fe6c8c19a9f769887cf9f103b719364`
- **Verification:** **CLEAN PASS** — `python -W error verify_bpbc_boundary_calibration.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BpbcBoundaryCalibration.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q sequential-ranking suites confirming pairwise margin preservation under bounded gates g in [0, 1], top-2 membership invariance, and tight editable crossing swap witness
- Formalized 20 Init-only Lean 4.36.0 theorems including calibration_delta_upper_bound, calibration_delta_lower_bound, and strict_order_preservation (ALL_ZERO_BAD)
