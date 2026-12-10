# Vanishing of Multiple Zeta Values Over Global Function Fields (`arXiv:2612.09068`)

- **Cycle:** `#3088` | **Contrib:** `#24978` | **Sweep:** `#27769`
- **Opportunity ID:** `OPP-2026-12-10-27674`
- **Domain:** `Number Theory (math.NT)`
- **Python Verifier (`-W error`):** [`verify_function_field_mzv.py`](./verify_function_field_mzv.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=48b9ab21463da5ba1876153eb2a29b5c6820686d88af813bed9cb17e531d1c27`
- **Lean 4.36.0 Module:** [`FunctionFieldMZVs.lean`](./FunctionFieldMZVs.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies F_p power-sum cancellation at p=3,5,7, Lucas multinomial mod-p carry-free decomposition eq:carry free decomposition, and empty U_n(-s) vanishing below n*(p-1) main thoerem_1.

- Verified 3 exact number-theoretic F_p suites confirming sum_{f in F_p} f^k = -1 iff (p-1)|k, base-5 carry-free multinomial equivalence at s=-12, and empty U_2(-s) witnesses
- Formalized 20 Init-only Lean 4.36.0 theorems including carry_free_digit_sum_bound, empty_u_set_below_threshold, and multinomial_partition_sum (ALL_ZERO_BAD)
