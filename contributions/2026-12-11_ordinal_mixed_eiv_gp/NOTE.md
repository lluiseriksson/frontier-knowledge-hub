# Gaussian Process Regression with Ordinal Mixed Inputs (`arXiv:2612.17297`)

- **Cycle:** `#3487` | **Contrib:** `#27242` | **Sweep:** `#30393`
- **Opportunity ID:** `OPP-2026-12-11-30298`
- **Domain:** `Methodology (stat.ME); Machine Learning (stat.ML)`
- **Python Verifier (`-W error`):** [`verify_ordinal_mixed_eiv_gp.py`](./verify_ordinal_mixed_eiv_gp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d86333375e21efcc4cdafa7eaadc30dafc5c4b9c9ed9ecf907186270aa4b0f29`
- **Lean 4.36.0 Module:** [`OrdinalMixedEivGp.lean`](./OrdinalMixedEivGp.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies stick-breaking ordinal mass conservation t_k v_k + t_k(1 - v_k) = t_k = pi_k + pi_{k+1} & truncated interval equivalence (eq:threshold-gibbs-main), exact rational 2x2 Schur-complement GP posterior variance contraction (eq:surface-gp-conditional-app), and L2/L4 metric sandwich.

- Verified 3 exact-Q EIV-GP suites confirming Gibbs stick-breaking mass invariance, exact Schur-complement covariance contraction, and L2/L4 metric sandwich
- Formalized 20 Init-only Lean 4.36.0 theorems including stick_breaking_pair_mass_conserved, threshold_interval_affine_equiv, and schur_complement_contraction (ALL_ZERO_BAD)
