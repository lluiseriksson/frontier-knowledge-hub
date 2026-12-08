# Sweep #19886 — Linear biharmonic Dirichlet problems on perturbed cones involving the Rellich potential (`arXiv:2612.11285`, Cycle #1879)

- **Date:** 2026-12-08
- **Paper:** *Linear biharmonic Dirichlet problems on perturbed cones involving the Rellich potential*, `arXiv:2612.11285` (`Partial Differential Equations & Rellich Inequalities (math.AP)`)
- **Contribution:** [#18390 — `contributions/2026-12-08_rellich_biharmonic_perturbed_cones/NOTE.md`](../contributions/2026-12-08_rellich_biharmonic_perturbed_cones/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19916` | **Verifier SHA-256:** `a81359e9332d34fe9d5d1a2850e8f510c69cdaf535389e2971de9c19d2ccce4f`
- **Verification:** **CLEAN PASS** — `python -W error verify_rellich_biharmonic_perturbed_cones.py` -> `CHECKS=95`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RellichBiharmonicPerturbedCones.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q Rellich constants R_d for d=1..12 (R_4=0, R_5=25/16), shifted spherical harmonic symbols >= R_d, discrete Fourier |Delta|^2 == |D^2|^2, and J_lambda monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems for critical dimension d=4 Rellich vanishing, d>=5 positivity, and biharmonic Fourier Hessian equality (ALL_ZERO_BAD)
