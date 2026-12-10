# Lucas numbers as quasi-tree counts of orientable bouquets without plane partial duals (`arXiv:2612.08474`)

- **Cycle:** `#3298` | **Contrib:** `#25883` | **Sweep:** `#28869`
- **Opportunity ID:** `OPP-2026-12-10-28774`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_lucas_quasitree_bouquets.py`](./verify_lucas_quasitree_bouquets.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b7a2db5a2aa7f58f2322b71628c9fa98db98c04835787716739533fd9f3e1104`
- **Lean 4.36.0 Module:** [`LucasQuasitreeBouquets.lean`](./LucasQuasitreeBouquets.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact skew-adjacency determinant quasi-tree counts det(I_3 + S_{w3}) = 4 = L_3 and det(I_5 + S_{w5}) = 11 = L_5 on non-bipartite bouquets (eq:MQT, thm:main), Lucas-Fibonacci identity F_{n+1} + F_{n-1} = L_n (eq:pendant), and mod-2 intersection graphs K_3 & C_5 (eq:reduction).

- Verified 3 exact combinatorial-topological suites confirming orientable bouquet quasi-tree determinants L_3=4 and L_5=11, pendant eta recurrences, and odd-cycle obstruction
- Formalized 20 Init-only Lean 4.36.0 theorems including skew_adj_matrix_det3_lucas, lucas_fib_identity_step, and ribbon_graph_euler_char (ALL_ZERO_BAD)
