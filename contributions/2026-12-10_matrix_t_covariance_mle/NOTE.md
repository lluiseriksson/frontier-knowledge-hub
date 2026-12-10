# Covariance Maximum Likelihood Estimation for Matrix-Variate t-Distributions: A Unified Treatment Across Sample Regimes (`arXiv:2612.09275`)

- **Cycle:** `#3021` | **Contrib:** `#24536` | **Sweep:** `#27257`
- **Opportunity ID:** `OPP-2026-12-10-27162`
- **Domain:** `Statistics Theory & Machine Learning (stat.ML; cs.LG; math.ST)`
- **Python Verifier (`-W error`):** [`verify_matrix_t_mle.py`](./verify_matrix_t_mle.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2b34a3c0946cea8d7a372306190907cf769e41bb0644ab1ba683cf1f28198ea1`
- **Lean 4.36.0 Module:** [`MatrixTCovarianceMLE.lean`](./MatrixTCovarianceMLE.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies matrix-variate t fixed-point weight monotonicity Psi(t) and t*Psi(t) lem:base / eq:fixed_true, SPD cone preservation under fixed-point recursion W_{l+1} = F(W_l), and Fisher metric curvature bound (nu + np)/(nu + np + 2) < 1 prop:eW_fim.

- Verified 3 exact-Q suites covering Tyler/matrix-t Psi monotonicity, exact rational 2x2 SPD fixed-point iterates, and Fisher curvature ratios
- Formalized 20 Init-only Lean 4.36.0 theorems including t_psi_strict_cleared, psi_weight_antitone_cleared, and spd_2x2_sym_det_pos (ALL_ZERO_BAD)
