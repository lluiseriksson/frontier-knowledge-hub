# Sweep #27769 — Vanishing of Multiple Zeta Values Over Global Function Fields (`arXiv:2612.09068`, Cycle #3088)

- **Date:** 2026-12-10
- **Paper:** *Vanishing of Multiple Zeta Values Over Global Function Fields*, `arXiv:2612.09068` (`Number Theory (math.NT)`)
- **Contribution:** [#24978 — `contributions/2026-12-10_function_field_mzv/NOTE.md`](../contributions/2026-12-10_function_field_mzv/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27674` | **Verifier SHA-256:** `48b9ab21463da5ba1876153eb2a29b5c6820686d88af813bed9cb17e531d1c27`
- **Verification:** **CLEAN PASS** — `python -W error verify_function_field_mzv.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FunctionFieldMZVs.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact number-theoretic F_p suites confirming sum_{f in F_p} f^k = -1 iff (p-1)|k, base-5 carry-free multinomial equivalence at s=-12, and empty U_2(-s) witnesses
- Formalized 20 Init-only Lean 4.36.0 theorems including carry_free_digit_sum_bound, empty_u_set_below_threshold, and multinomial_partition_sum (ALL_ZERO_BAD)
