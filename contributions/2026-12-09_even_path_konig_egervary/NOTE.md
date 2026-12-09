# On the Konig-Egervary Theorem for Even-Order Paths in Graphs without Short Cycles (`arXiv:2612.10172`)

- **Cycle:** `#2666` | **Contrib:** `#21901` | **Sweep:** `#24232`
- **Opportunity ID:** `OPP-2026-12-09-24137`
- **Domain:** `Combinatorics, Graph Packing & Transversal Theory (math.CO)`
- **Python Verifier (`-W error`):** [`verify_even_path_konig_egervary.py`](./verify_even_path_konig_egervary.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=573d69cd9840fab59053d90017a653ec229460782a46832098fc4695c22daf08`
- **Lean 4.36.0 Module:** [`lean/EvenPathKonigEgervary.lean`](./lean/EvenPathKonigEgervary.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies even-order path k = 2s >= 4 Konig-Egervary duality nu_k = tau_k, modular label recurrence mod k, height monotonicity, and Hall check.

- Verified 3 exact-integer k=4/k=6 Konig-Egervary packing-transversal checks, modular recurrence a_{j+1} = b_j + g_j + 1 (mod k), and exhaustive Hall check
- Formalized 20 Init-only Lean 4.36.0 theorems including forest_ke_transfer, height_comparison_transitive, and disjoint_union_ke_gap (ALL_ZERO_BAD)
