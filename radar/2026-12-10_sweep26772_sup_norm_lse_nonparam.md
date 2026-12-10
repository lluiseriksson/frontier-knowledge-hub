# Sweep #26772 — Sup-norm convergence rates of nonparametric least squares estimators via local perturbations (`arXiv:2612.09358`, Cycle #2981)

- **Date:** 2026-12-10
- **Paper:** *Sup-norm convergence rates of nonparametric least squares estimators via local perturbations*, `arXiv:2612.09358` (`Statistics Theory & Nonparametric Regression (math.ST; cs.LG)`)
- **Contribution:** [#24126 — `contributions/2026-12-10_sup_norm_lse_nonparam/NOTE.md`](../contributions/2026-12-10_sup_norm_lse_nonparam/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26677` | **Verifier SHA-256:** `d041571c6e6e21a63eaabca59956a92f51d55001e35753a9f0832eebc6ed4d29`
- **Verification:** **CLEAN PASS** — `python -W error verify_sup_norm_lse.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SupNormLSENonparam.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering LSE excess loss decomposition, Cauchy-Schwarz cross-term bound, sup-norm bias-variance splitting, and L2 <= L_inf^2 domination
- Formalized 20 Init-only Lean 4.36.0 theorems including lse_pointwise_loss_expansion, cauchy_schwarz_two_point, and emp_l2_le_n_linf_sq (ALL_ZERO_BAD)
