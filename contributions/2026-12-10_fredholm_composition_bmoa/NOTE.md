# Fredholm composition and weighted composition operators on BMOA (`arXiv:2612.09682`)

- **Cycle:** `#2857` | **Contrib:** `#23247` | **Sweep:** `#25758`
- **Opportunity ID:** `OPP-2026-12-10-25663`
- **Domain:** `Complex Analysis & Operator Theory, Fredholm Composition on BMOA (math.FA)`
- **Python Verifier (`-W error`):** [`verify_fredholm_bmoa.py`](./verify_fredholm_bmoa.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=15d9bda0f01d919d4059e5b5578e6e0b4ed7e59185fee2ba5799015959baba34`
- **Lean 4.36.0 Module:** [`FredholmCompositionBMOA.lean`](./FredholmCompositionBMOA.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies negative Fredholm index additivity over Blaschke zero multiplicities, exact multiplier oscillation algebraic identity, and Schwarz-Pick Bloch ceiling 125/32.

- Verified 3 exact-Q suites covering Fredholm index multiplicity additivity (-6 on [2,1,3]), multiplier oscillation expansion, and Bloch bound |f'(0.6)| <= 125/32
- Formalized 20 Init-only Lean 4.36.0 theorems including multiplier_oscillation_identity, fredholm_invertible_iff_zero_zeros, and automorphism_schwarz_pick_balance (ALL_ZERO_BAD)
