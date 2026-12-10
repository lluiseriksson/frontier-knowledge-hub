# Base-Preserving Boundary Calibration for LLM-Enhanced Sequential Recommendation (`arXiv:2612.08653`)

- **Cycle:** `#3250` | **Contrib:** `#25505` | **Sweep:** `#28376`
- **Opportunity ID:** `OPP-2026-12-10-28281`
- **Domain:** `Information Retrieval (cs.IR)`
- **Python Verifier (`-W error`):** [`verify_bpbc_boundary_calibration.py`](./verify_bpbc_boundary_calibration.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e1419e16e0d9628267d67acbe7821c4a1fe6c8c19a9f769887cf9f103b719364`
- **Lean 4.36.0 Module:** [`BpbcBoundaryCalibration.lean`](./BpbcBoundaryCalibration.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies BPBC pairwise order preservation margin s_0(i) - s_0(j) > c(i) + c(j) => s(i) > s(j) (Thm 1), top-K boundary locality invariance for A_u={0, 1} (Thm 2), and editable boundary crossing condition (Thm 3).

- Verified 3 exact-Q sequential-ranking suites confirming pairwise margin preservation under bounded gates g in [0, 1], top-2 membership invariance, and tight editable crossing swap witness
- Formalized 20 Init-only Lean 4.36.0 theorems including calibration_delta_upper_bound, calibration_delta_lower_bound, and strict_order_preservation (ALL_ZERO_BAD)
