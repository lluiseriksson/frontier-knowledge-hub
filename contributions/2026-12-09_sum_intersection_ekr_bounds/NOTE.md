# Stability and exact bounds in sum-intersection Erdos-Ko-Rado problems (`arXiv:2612.10302`)

- **Cycle:** `#2620` | **Contrib:** `#21855` | **Sweep:** `#24186`
- **Opportunity ID:** `OPP-2026-12-09-24091`
- **Domain:** `Combinatorics & Extremal Set Theory (math.CO)`
- **Python Verifier (`-W error`):** [`verify_sum_intersection_ekr_bounds.py`](./verify_sum_intersection_ekr_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f62e17ccb5b1e5fd1cff42843bf5d325f76bf3c9963b8c5398a346e24222e186`
- **Lean 4.36.0 Module:** [`lean/SumIntersectionEkrBounds.lean`](./lean/SumIntersectionEkrBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies EKR/FKN sum-intersection bounds C(n-1,k-1), shifted thresholds C(ell,2)*(t'-1)+C(ell-1,2)+1, and binomial absorption k*C(n,k)=n*C(n-1,k-1).

- Verified 3 exact-integer EKR/FKN threshold, sub-threshold (1210), and 42 binomial absorption identity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ekr_le_full_via_absorption, fkn_shift_difference, and tri_pair_identity (ALL_ZERO_BAD)
