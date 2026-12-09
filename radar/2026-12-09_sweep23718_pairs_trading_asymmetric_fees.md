# Sweep #23718 — Corners of Free Boundaries in Pairs Trading with Asymmetric Fees (`arXiv:2612.10380`, Cycle #2597)

- **Date:** 2026-12-09
- **Paper:** *Corners of Free Boundaries in Pairs Trading with Asymmetric Fees*, `arXiv:2612.10380` (`Optimization and Control, Pairs Trading Free Boundaries (math.OC)`)
- **Contribution:** [#21487 — `contributions/2026-12-09_pairs_trading_asymmetric_fees/NOTE.md`](../contributions/2026-12-09_pairs_trading_asymmetric_fees/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23623` | **Verifier SHA-256:** `c10c4928068fb363383a5f6e63a9fa1e79f054cd21872c0b6755a75c287f3183`
- **Verification:** **CLEAN PASS** — `python -W error verify_pairs_trading_asymmetric_fees.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PairsTradingAsymmetricFees.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q asymmetric switching cost cancellation, payoff bounds, and regime transition checks
- Formalized 20 Init-only Lean 4.36.0 theorems including unwind_pair_negative, flip_fee_pos, and horizon_tau_nonneg (ALL_ZERO_BAD)
