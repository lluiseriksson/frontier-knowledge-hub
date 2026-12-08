# Sweep #19932 — NP-Completeness of the Airplane Refueling Problem (`arXiv:2612.10978`, Cycle #1925)

- **Date:** 2026-12-08
- **Paper:** *NP-Completeness of the Airplane Refueling Problem*, `arXiv:2612.10978` (`Combinatorial Optimization & Scheduling Hardness (cs.DS)`)
- **Contribution:** [#18436 — `contributions/2026-12-08_airplane_refueling_np_completeness/NOTE.md`](../contributions/2026-12-08_airplane_refueling_np_completeness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19962` | **Verifier SHA-256:** `6436a24b91e78126dd0c4169afc4b31f10a5f45e2be03a62f2991078082b05b9`
- **Verification:** **CLEAN PASS** — `python -W error verify_airplane_refueling_np_completeness.py` -> `CHECKS=498`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AirplaneRefuelingNpCompleteness.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 498 exact-Q S_n permutation moment invariants I_1, I_2, I_3 and shifted reciprocal defect lower bounds
- Formalized 20 Init-only Lean 4.36.0 theorems for telescoping schedule moments, quadratic Partition gaps, and reverse dropout indexing (ALL_ZERO_BAD)
