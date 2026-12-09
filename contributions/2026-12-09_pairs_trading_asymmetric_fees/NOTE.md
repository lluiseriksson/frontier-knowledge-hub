# Corners of Free Boundaries in Pairs Trading with Asymmetric Fees (`arXiv:2612.10380`)

- **Cycle:** `#2597` | **Contrib:** `#21487` | **Sweep:** `#23718`
- **Opportunity ID:** `OPP-2026-12-09-23623`
- **Domain:** `Optimization and Control, Pairs Trading Free Boundaries (math.OC)`
- **Python Verifier (`-W error`):** [`verify_pairs_trading_asymmetric_fees.py`](./verify_pairs_trading_asymmetric_fees.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c10c4928068fb363383a5f6e63a9fa1e79f054cd21872c0b6755a75c287f3183`
- **Lean 4.36.0 Module:** [`lean/PairsTradingAsymmetricFees.lean`](./lean/PairsTradingAsymmetricFees.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies round-trip asymmetric switching cost negativity (x - qp) + (-x - qm) < 0, regime transition matrix C entries, and tau horizon linearity.

- Verified 3 exact-Q asymmetric switching cost cancellation, payoff bounds, and regime transition checks
- Formalized 20 Init-only Lean 4.36.0 theorems including unwind_pair_negative, flip_fee_pos, and horizon_tau_nonneg (ALL_ZERO_BAD)
