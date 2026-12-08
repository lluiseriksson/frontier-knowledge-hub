# Semi-random MAX-k-CSP in (2 - eps)^n Time (`arXiv:2612.10895`)

- **Cycle:** `#1954` | **Contrib:** `#18465` | **Sweep:** `#19961`
- **Opportunity ID:** `OPP-2026-12-08-19991`
- **Domain:** `Computational Complexity (cs.CC)`
- **Python Verifier (`-W error`):** [`verify_semirandom_max_kcsp_subexp.py`](./verify_semirandom_max_kcsp_subexp.py) — `CHECKS=222`, `OVERALL: ALL PASS`, `CERT_SHA256=5feb7813c8ae3b254c1d5a1da240c40f9bb439d24640c0703d048fc3177333ca`
- **Lean 4.36.0 Module:** [`lean/SemirandomMaxKcspSubexp.lean`](./lean/SemirandomMaxKcspSubexp.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Solves semi-random MAX-k-CSP under literal-sign flips in deterministic (2 - eps)^n time via zero-symmetric discrete clause derivatives with P[D_{C,v} != 0] >= 2^{1-k} and variance splitters.

- Verified 222 exact-Q literal-sign ensemble discrete derivatives (0 mean, >= 2^{1-k} nonzero rate) and splitter floor |T_a| >= n - ((2k+a)/a)|R|
- Formalized 20 Init-only Lean 4.36.0 theorems including discDeriv_pair_sum_zero, one_clause_prob_denom_le, and splitter_good_floor_scaled (ALL_ZERO_BAD)
