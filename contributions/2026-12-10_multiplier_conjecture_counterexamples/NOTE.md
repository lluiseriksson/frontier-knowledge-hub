# Five infinite families of counterexamples to the multiplier conjecture (`arXiv:2612.09665`)

- **Cycle:** `#2860` | **Contrib:** `#23250` | **Sweep:** `#25761`
- **Opportunity ID:** `OPP-2026-12-10-25666`
- **Domain:** `Combinatorics & Algebraic Design Theory, Difference Sets (math.CO)`
- **Python Verifier (`-W error`):** [`verify_multiplier_counterexamples.py`](./verify_multiplier_counterexamples.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=936a5e863089a1db1d9983882faa6f6436d0a296b2b4687f0707e4d884508742`
- **Lean 4.36.0 Module:** [`MultiplierCounterexamples.lean`](./MultiplierCounterexamples.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies smallest counterexample (765, 192, 48) in Z_3^2 x Z_85 (k(k-1)=lambda(v-1)=36672, n=144, 2|n, 2 nmid v, gcd=9), Ionin parameter lifting, and arithmetic coprimality tau*mu | Q-1.

- Verified 3 exact-integer/Q suites covering McF family (q=3,d=1) parameters for m=2,3,4, arithmetic conditions when q nmid m vs m=3 failure, and Ionin base expansion
- Formalized 20 Init-only Lean 4.36.0 theorems including sym_design_balance_identity, ionin_m2_h_identity, and smallest_counterexample_design_eq (ALL_ZERO_BAD)
