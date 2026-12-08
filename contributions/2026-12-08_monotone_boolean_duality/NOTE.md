# Monotone Boolean Duality Testing in N^{O(sqrt(log N/log log N))} Time (`arXiv:2612.11633`)

- **Cycle:** `#2001` | **Contrib:** `#18512` | **Sweep:** `#20008`
- **Opportunity ID:** `OPP-2026-12-08-20038`
- **Domain:** `Computational Complexity & Monotone Hypergraphs (cs.CC)`
- **Python Verifier (`-W error`):** [`verify_monotone_boolean_duality.py`](./verify_monotone_boolean_duality.py) — `CHECKS=8`, `OVERALL: ALL PASS`, `CERT_SHA256=9031e3e4b8df6d85848cc037a90019e13af23f02d5cd8cd77e4e5772aee50dba`
- **Lean 4.36.0 Module:** [`lean/MonotoneBooleanDuality.lean`](./lean/MonotoneBooleanDuality.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies clutter minimal-transversal duality F_H = D_L <-> L = Tr(H), involution Tr(Tr(H)) = H, and predictor universe envelope R <= N - 2.

- Verified 8 exact combinatorial minimal-hitting-set dualizations (K3, C4, K4, P4), incomplete-witness separations, and input-size bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including predictor_weight_le_size_minus_two, de_morgan_and_or, and dualFlip_involutive (ALL_ZERO_BAD)
