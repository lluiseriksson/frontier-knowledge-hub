# Perception-Aware Structured Coding for Gaussian Source with Limited Common Randomness (`arXiv:2612.11482`)

- **Cycle:** `#2123` | **Contrib:** `#18789` | **Sweep:** `#20575`
- **Opportunity ID:** `OPP-2026-12-08-20605`
- **Domain:** `Rate-Distortion-Perception & Optimal Transport (cs.IT, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_gaussian_drcp_wasserstein_bounds.py`](./verify_gaussian_drcp_wasserstein_bounds.py) — `CHECKS=7`, `OVERALL: ALL PASS`, `CERT_SHA256=78893344e62224065946a1ac1eb3677d2fd6cad126b1e01c34099ec397dd4092`
- **Lean 4.36.0 Module:** [`lean/GaussianDrcpWassersteinBounds.lean`](./lean/GaussianDrcpWassersteinBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Gaussian W2^2 perception discrepancy (sigma_X - sigma_Xhat)^2 >= 0 and Theis-Wagner D(R) <= D(R, 0) <= 2 D(R) sandwich bounds.

- Verified 7 exact-Q Gaussian W2 mismatch evaluations and perfect-perception distortion sandwich inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems including w2Sq_symm, dStd_le_dPerfect, and dPerfect_le_two_dStd (ALL_ZERO_BAD)
