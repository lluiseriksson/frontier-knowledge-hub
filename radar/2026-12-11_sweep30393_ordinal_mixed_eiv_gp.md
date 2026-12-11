# Sweep #30393 — Gaussian Process Regression with Ordinal Mixed Inputs (`arXiv:2612.17297`, Cycle #3487)

- **Date:** 2026-12-11
- **Paper:** *Gaussian Process Regression with Ordinal Mixed Inputs*, `arXiv:2612.17297` (`Methodology (stat.ME); Machine Learning (stat.ML)`)
- **Contribution:** [#27242 — `contributions/2026-12-11_ordinal_mixed_eiv_gp/NOTE.md`](../contributions/2026-12-11_ordinal_mixed_eiv_gp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30298` | **Verifier SHA-256:** `d86333375e21efcc4cdafa7eaadc30dafc5c4b9c9ed9ecf907186270aa4b0f29`
- **Verification:** **CLEAN PASS** — `python -W error verify_ordinal_mixed_eiv_gp.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OrdinalMixedEivGp.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q EIV-GP suites confirming Gibbs stick-breaking mass invariance, exact Schur-complement covariance contraction, and L2/L4 metric sandwich
- Formalized 20 Init-only Lean 4.36.0 theorems including stick_breaking_pair_mass_conserved, threshold_interval_affine_equiv, and schur_complement_contraction (ALL_ZERO_BAD)
