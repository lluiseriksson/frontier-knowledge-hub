# Sweep #25748 — Almost sure and moment exponential stability of regime-switching diffusions with renewal-driven impulses (`arXiv:2612.09707`, Cycle #2847)

- **Date:** 2026-12-10
- **Paper:** *Almost sure and moment exponential stability of regime-switching diffusions with renewal-driven impulses*, `arXiv:2612.09707` (`Stochastic Processes & Hybrid Systems, Markov-Renewal Impulses (math.PR)`)
- **Contribution:** [#23237 — `contributions/2026-12-10_regime_switching_renewal_stability/NOTE.md`](../contributions/2026-12-10_regime_switching_renewal_stability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25653` | **Verifier SHA-256:** `27bc484f3799aaa113f1d8b8d0eff91279d3860cc2453a537f6c1a8ca8b4e0af`
- **Verification:** **CLEAN PASS** — `python -W error verify_regime_switching_stability.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RegimeSwitchingRenewalStability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering regime-averaged Lyapunov exponents, Markov-renewal kernel sum conservation, and p-th moment Jensen gaps
- Formalized 20 Init-only Lean 4.36.0 theorems including moment_exceeds_sample_gap, volatility_stabilizes_drift, and stationary_detailed_balance_2x2 (ALL_ZERO_BAD)
