# Sweep #24238 — Sharp Ap Bounds for One-Sided Calderon--Zygmund Operators (`arXiv:2612.10151`, Cycle #2672)

- **Date:** 2026-12-09
- **Paper:** *Sharp Ap Bounds for One-Sided Calderon--Zygmund Operators*, `arXiv:2612.10151` (`Harmonic Analysis & Operator Theory, One-Sided Ap Weights (math.CA, math.FA)`)
- **Contribution:** [#21907 — `contributions/2026-12-09_one_sided_ap_calderon_zygmund/NOTE.md`](../contributions/2026-12-09_one_sided_ap_calderon_zygmund/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24143` | **Verifier SHA-256:** `0871d4bd2dd2c7466ec82d82b23aac410545c48f20cfe4b4b1344c44a40b669e`
- **Verification:** **CLEAN PASS** — `python -W error verify_one_sided_ap_calderon_zygmund.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OneSidedApCalderonZygmund.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Holder dual exponents (p=2,3), discrete A_p weight characteristics >= 1, and Carleson sum packing inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems including a2_cs_gap_identity, a2_characteristic_ge_one, and carleson_packing_additivity (ALL_ZERO_BAD)
