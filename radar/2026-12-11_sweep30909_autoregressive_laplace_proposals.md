# Sweep #30909 — Autoregressive proposals based upon Laplace approximations (`arXiv:2612.17215`, Cycle #3558)

- **Date:** 2026-12-11
- **Paper:** *Autoregressive proposals based upon Laplace approximations*, `arXiv:2612.17215` (`Computation (stat.CO); Methodology (stat.ME)`)
- **Contribution:** [#27673 — `contributions/2026-12-11_autoregressive_laplace_proposals/NOTE.md`](../contributions/2026-12-11_autoregressive_laplace_proposals/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30369` | **Verifier SHA-256:** `66da571ce2d5e5161368e08cfff3572092dd18d76aaee731d189dcf0dab2d574`
- **Verification:** **CLEAN PASS** — `python -W error verify_autoregressive_laplace_proposals.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AutoregressiveLaplaceProposals.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q MCMC-tuning suites confirming derivative-Gram positive definiteness, Gaussian tilt calibration, and d_n = O(n^{1/2}) cubic bound
- Formalized 20 Init-only Lean 4.36.0 theorems including gram_det_factorization, gram_diag_formula, and factor_sv_model_199_params (ALL_ZERO_BAD)
