# A mean-square lower bound for the Ford-circle density (`arXiv:2612.09915`)

- **Cycle:** `#2777` | **Contrib:** `#22797` | **Sweep:** `#25233`
- **Opportunity ID:** `OPP-2026-12-09-25138`
- **Domain:** `Analytic Number Theory & Horocycle Equidistribution, Ford-Circle Density (math.NT)`
- **Python Verifier (`-W error`):** [`verify_ford_circle_density.py`](./verify_ford_circle_density.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3845a6c81d50eac309cd5a96680020d3926650351a135075074c86f6145d44eb`
- **Lean 4.36.0 Module:** [`lean/FordCircleDensity.lean`](./lean/FordCircleDensity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies signed dilation mollifier ([1, -7, 14, -8]) annihilating orders 0..2, all 32 Farey F_10 Ford circle tangencies, and constant drift invariance (-71/240).

- Verified 3 exact-Q suites covering dilation weights (1/2, -7/8, 7/16, -1/16) -> C_q coeffs [1, -7, 14, -8], all 528 pairs in Farey F_10 (32 tangencies), and drift invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including fordTangentGap_factor, fordTangentGap_disjoint_of_ge1, and mollifierOp_shift_inv (ALL_ZERO_BAD)
