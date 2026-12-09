# Exact Asymptotic Behaviour of the Sharp Constant and Almost Extremisers for Hardy's Inequality in L_p (`arXiv:2612.10593`)

- **Cycle:** `#2520` | **Contrib:** `#21410` | **Sweep:** `#23641`
- **Opportunity ID:** `OPP-2026-12-09-23546`
- **Domain:** `Classical Analysis, Sharp Hardy L_p Constant & Asymptotics (math.CA)`
- **Python Verifier (`-W error`):** [`verify_hardy_lp_sharp_asymptotic.py`](./verify_hardy_lp_sharp_asymptotic.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fd829fcdc7590ddb8a416d2f6e4a83a55ab9d080bf4f6288541494475e948377`
- **Lean 4.36.0 Module:** [`lean/HardyLpSharpAsymptotic.lean`](./lean/HardyLpSharpAsymptotic.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies discrete L_2 Hardy inequality factor 4, monotone L_p constants (p/(p-1))^p, and finite-interval asymptotic sub-optimality.

- Verified 3 exact-Q discrete Hardy L_2 sums, decreasing (p/(p-1))^p hierarchy, and finite-interval constant corrections
- Formalized 20 Init-only Lean 4.36.0 theorems including discrete_hardy_two_terms, interval_shift_inv, and sub_constant_strict_gap (ALL_ZERO_BAD)
