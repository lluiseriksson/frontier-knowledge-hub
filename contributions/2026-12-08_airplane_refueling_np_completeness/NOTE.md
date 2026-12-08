# NP-Completeness of the Airplane Refueling Problem (`arXiv:2612.10978`)

- **Cycle:** `#1925` | **Contrib:** `#18436` | **Sweep:** `#19932`
- **Opportunity ID:** `OPP-2026-12-08-19962`
- **Domain:** `Combinatorial Optimization & Scheduling Hardness (cs.DS)`
- **Python Verifier (`-W error`):** [`verify_airplane_refueling_np_completeness.py`](./verify_airplane_refueling_np_completeness.py) — `CHECKS=498`, `OVERALL: ALL PASS`, `CERT_SHA256=6436a24b91e78126dd0c4169afc4b31f10a5f45e2be03a62f2991078082b05b9`
- **Lean 4.36.0 Module:** [`lean/AirplaneRefuelingNpCompleteness.lean`](./lean/AirplaneRefuelingNpCompleteness.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves Airplane Refueling and Shifted Reciprocal Sum are NP-complete via permutation-invariant polynomial moment identities I_1, I_2, I_3 and quadratic Partition defect gaps.

- Verified 498 exact-Q S_n permutation moment invariants I_1, I_2, I_3 and shifted reciprocal defect lower bounds
- Formalized 20 Init-only Lean 4.36.0 theorems for telescoping schedule moments, quadratic Partition gaps, and reverse dropout indexing (ALL_ZERO_BAD)
