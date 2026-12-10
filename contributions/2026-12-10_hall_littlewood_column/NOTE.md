# Changing parameters in Hall--Littlewood functions: single column (`arXiv:2612.08773`)

- **Cycle:** `#3207` | **Contrib:** `#25462` | **Sweep:** `#28333`
- **Opportunity ID:** `OPP-2026-12-10-28238`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_hall_littlewood_column.py`](./verify_hall_littlewood_column.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9684db36d1b581d827261a2587cf5e1fdfe9ac8fb9985ca3833f920b48b64a78`
- **Lean 4.36.0 Module:** [`HallLittlewoodColumn.lean`](./HallLittlewoodColumn.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies SYT cocharge Kostka-Foulkes expansion summing to [3]!_q = (1+q)*(1+q+q^2) eq:chargeformula, involutive descent reversal D^r th:cD=cDr, and single-column parameter specialization th:fprincsums/th:blam1nmain.

- Verified 3 exact-Q symmetric-function suites confirming n=3 Kostka-Foulkes [3]!_q factorization, involutive descent reversal D^r, and principal weights v_1(j) + j = n
- Formalized 20 Init-only Lean 4.36.0 theorems including q_factorial_three_identity, reversal_involution, and descent_complement_bound (ALL_ZERO_BAD)
