# Approximation properties of Banach spaces and their Lipschitz-free spaces (`arXiv:2612.10642`)

- **Cycle:** `#2501` | **Contrib:** `#21006` | **Sweep:** `#23177`
- **Opportunity ID:** `OPP-2026-12-09-22703`
- **Domain:** `Banach Spaces, Lipschitz-Free Approximation Properties & Operators (math.FA)`
- **Python Verifier (`-W error`):** [`verify_lipschitz_free_approx.py`](./verify_lipschitz_free_approx.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3983814a08a944c1f831fa2303bc2f8b14db21b124d7e05f3b69799de0016e33`
- **Lean 4.36.0 Module:** [`lean/LipschitzFreeApprox.lean`](./lean/LipschitzFreeApprox.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies molecule difference bound |(Tx-Sx)-(Ty-Sy)|/d <= (|Tx-Sx|+|Ty-Sy|)/d, weighted l1 doubling sum |a_k|rho_k <= 2s, and BAP triangle.

- Verified 3 exact-Q Lipschitz-free molecule bounds, dyadic weighted l1 doubling lemma, and bounded approximation projection error checks
- Formalized 20 Init-only Lean 4.36.0 theorems including op_diff_mol_add_cancel, op_diff_mol_bound_sum, and weighted_sum_two_doubling (ALL_ZERO_BAD)
