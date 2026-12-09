# The factor of 2 in rational approximation (`arXiv:2612.10706`)

- **Cycle:** `#2465` | **Contrib:** `#20970` | **Sweep:** `#23141`
- **Opportunity ID:** `OPP-2026-12-09-22667`
- **Domain:** `Rational Approximation & Diagonal Pade Factor-of-2 Theory (math.NA)`
- **Python Verifier (`-W error`):** [`verify_pade_factor_two_ratio.py`](./verify_pade_factor_two_ratio.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=139b290eeb1cdb5838a5de957dbf9d4d4d73274c4e8f60edf016a5e56e2acbef`
- **Lean 4.36.0 Module:** [`lean/PadeFactorTwoRatio.lean`](./lean/PadeFactorTwoRatio.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact diagonal [n/n] Pade exp(z) order 2n+1 vs polynomial n+1 factor-of-2 freedom, partial-fraction rational identities, and interpolation node accounting.

- Verified 3 exact-Q [n/n] Pade exp(z) Taylor matching (n=1,2,3), partial-fraction node evaluation, and order factor ratio 2*polyOrd - 1 checks
- Formalized 20 Init-only Lean 4.36.0 theorems including pade_extra_freedom, pade_strict_factor_advantage, and interpolation_nodes_exact (ALL_ZERO_BAD)
