# Sweep #25747 — An Optimal Periodic Dividend and Risk Control Problem for an Insurance Company with Fixed Transaction Costs (`arXiv:2612.09710`, Cycle #2846)

- **Date:** 2026-12-10
- **Paper:** *An Optimal Periodic Dividend and Risk Control Problem for an Insurance Company with Fixed Transaction Costs*, `arXiv:2612.09710` (`Stochastic Optimal Control & Risk Theory, Periodic Dividend Control (math.OC)`)
- **Contribution:** [#23236 — `contributions/2026-12-10_periodic_dividend_risk_control/NOTE.md`](../contributions/2026-12-10_periodic_dividend_risk_control/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25652` | **Verifier SHA-256:** `e0798ca8654685b9f4bf2fa646ec852e1c1f8688fb80b306de3c3c900b7261a5`
- **Verification:** **CLEAN PASS** — `python -W error verify_periodic_dividend_control.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PeriodicDividendRiskControl.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering reinsurance retention drift differences, alpha=2 impulse barrier loss/gain regimes, and diffusion scaling 9/32
- Formalized 20 Init-only Lean 4.36.0 theorems including drift_step_difference, small_dividend_dominated, and unit_slope_dividend_loss (ALL_ZERO_BAD)
