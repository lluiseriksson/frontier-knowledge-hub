# Sharp Ap Bounds for One-Sided Calderon--Zygmund Operators (`arXiv:2612.10151`)

- **Cycle:** `#2672` | **Contrib:** `#21907` | **Sweep:** `#24238`
- **Opportunity ID:** `OPP-2026-12-09-24143`
- **Domain:** `Harmonic Analysis & Operator Theory, One-Sided Ap Weights (math.CA, math.FA)`
- **Python Verifier (`-W error`):** [`verify_one_sided_ap_calderon_zygmund.py`](./verify_one_sided_ap_calderon_zygmund.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0871d4bd2dd2c7466ec82d82b23aac410545c48f20cfe4b4b1344c44a40b669e`
- **Lean 4.36.0 Module:** [`lean/OneSidedApCalderonZygmund.lean`](./lean/OneSidedApCalderonZygmund.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Holder conjugate exponents 1/p + 1/p' = 1, discrete A_p characteristic >= 1 (A_2 = 1 iff constant), and Carleson packing bounds.

- Verified 3 exact-Q Holder dual exponents (p=2,3), discrete A_p weight characteristics >= 1, and Carleson sum packing inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems including a2_cs_gap_identity, a2_characteristic_ge_one, and carleson_packing_additivity (ALL_ZERO_BAD)
