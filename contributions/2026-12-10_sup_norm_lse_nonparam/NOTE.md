# Sup-norm convergence rates of nonparametric least squares estimators via local perturbations (`arXiv:2612.09358`)

- **Cycle:** `#2981` | **Contrib:** `#24126` | **Sweep:** `#26772`
- **Opportunity ID:** `OPP-2026-12-10-26677`
- **Domain:** `Statistics Theory & Nonparametric Regression (math.ST; cs.LG)`
- **Python Verifier (`-W error`):** [`verify_sup_norm_lse.py`](./verify_sup_norm_lse.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d041571c6e6e21a63eaabca59956a92f51d55001e35753a9f0832eebc6ed4d29`
- **Lean 4.36.0 Module:** [`SupNormLSENonparam.lean`](./SupNormLSENonparam.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies empirical LSE squared-loss expansion ||f_hat - Y||_2^2 - ||f* - Y||_2^2 = ||f_hat - f*||_2^2 - 2<xi, f_hat - f*>, Cauchy-Schwarz empirical norm inequality, sup-norm bias-variance triangle bound eq:upper_sieve_class, and Holder(1,L) Lipschitz stability.

- Verified 3 exact-Q suites covering LSE excess loss decomposition, Cauchy-Schwarz cross-term bound, sup-norm bias-variance splitting, and L2 <= L_inf^2 domination
- Formalized 20 Init-only Lean 4.36.0 theorems including lse_pointwise_loss_expansion, cauchy_schwarz_two_point, and emp_l2_le_n_linf_sq (ALL_ZERO_BAD)
