# Sweep #27257 — Covariance Maximum Likelihood Estimation for Matrix-Variate t-Distributions: A Unified Treatment Across Sample Regimes (`arXiv:2612.09275`, Cycle #3021)

- **Date:** 2026-12-10
- **Paper:** *Covariance Maximum Likelihood Estimation for Matrix-Variate t-Distributions: A Unified Treatment Across Sample Regimes*, `arXiv:2612.09275` (`Statistics Theory & Machine Learning (stat.ML; cs.LG; math.ST)`)
- **Contribution:** [#24536 — `contributions/2026-12-10_matrix_t_covariance_mle/NOTE.md`](../contributions/2026-12-10_matrix_t_covariance_mle/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27162` | **Verifier SHA-256:** `2b34a3c0946cea8d7a372306190907cf769e41bb0644ab1ba683cf1f28198ea1`
- **Verification:** **CLEAN PASS** — `python -W error verify_matrix_t_mle.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MatrixTCovarianceMLE.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Tyler/matrix-t Psi monotonicity, exact rational 2x2 SPD fixed-point iterates, and Fisher curvature ratios
- Formalized 20 Init-only Lean 4.36.0 theorems including t_psi_strict_cleared, psi_weight_antitone_cleared, and spd_2x2_sym_det_pos (ALL_ZERO_BAD)
