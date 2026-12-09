# Commuting pairs and harada numbers of Finite nilpotent Groups (`arXiv:2612.10552`)

- **Cycle:** `#2541` | **Contrib:** `#21431` | **Sweep:** `#23662`
- **Opportunity ID:** `OPP-2026-12-09-23567`
- **Domain:** `Finite Group Theory, Commuting Pairs & Harada Numbers (math.GR)`
- **Python Verifier (`-W error`):** [`verify_nilpotent_commuting_harada.py`](./verify_nilpotent_commuting_harada.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=80caf685f5561b05c33098f18e48bf46a4aa4a7d9160400808c42c03c22cbcc1`
- **Lean 4.36.0 Module:** [`lean/NilpotentCommutingHarada.lean`](./lean/NilpotentCommutingHarada.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Harada inequality chain D(G)^2 <= (N/k)^k <= C(G)^2 on D_4 and Q_8 and commuting pair cardinality |Omega| = N*k.

- Verified 3 exact-Q D_4/Q_8 Harada chains, commuting pair count |Omega|=40, and M(Z/6Z) <= k/N checks
- Formalized 20 Init-only Lean 4.36.0 theorems including commuting_count_monotone, harada_gap_nonneg, and marginal_pair_partition (ALL_ZERO_BAD)
