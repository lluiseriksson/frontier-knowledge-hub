# Beyond The Natural Range Of Unambiguous-SAT (`arXiv:2612.10474`)

- **Cycle:** `#2561` | **Contrib:** `#21451` | **Sweep:** `#23682`
- **Opportunity ID:** `OPP-2026-12-09-23587`
- **Domain:** `Computational Complexity, Precise CNF & Unambiguous-SAT Bounds (cs.CC)`
- **Python Verifier (`-W error`):** [`verify_unambiguous_sat_threshold.py`](./verify_unambiguous_sat_threshold.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a814d70aad18b7494ee21ded0c120e6384508b490f896f046aa9f7e49750d37b`
- **Lean 4.36.0 Module:** [`lean/UnambiguousSatThreshold.lean`](./lean/UnambiguousSatThreshold.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact binomial clause thresholds m(n)=3^n-1, f(n)=3^n-2^n, g(n)=3^n-2^n-2^{n-1} = 3q(n), and occurrence lower bound > q(n).

- Verified 3 exact binomial sum identities for m(n)/f(n)/g(n)/q(n) across n=1..9 and literal occurrence threshold bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including occ_lower_bound_gt_q, sat_g_triple_q, and sat_g_strictly_below_f (ALL_ZERO_BAD)
