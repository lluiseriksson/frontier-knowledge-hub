# Sweep #26782 — Bayesian Mediation Analysis for Integrative Microbiome - Metabolome Networks with Latent Mediators and Uncertain Metabolite Annotation (`arXiv:2612.09344`, Cycle #2991)

- **Date:** 2026-12-10
- **Paper:** *Bayesian Mediation Analysis for Integrative Microbiome - Metabolome Networks with Latent Mediators and Uncertain Metabolite Annotation*, `arXiv:2612.09344` (`Statistics Applications & Microbiome Networks (stat.AP)`)
- **Contribution:** [#24136 — `contributions/2026-12-10_bayesian_mediation_microbiome/NOTE.md`](../contributions/2026-12-10_bayesian_mediation_microbiome/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26687` | **Verifier SHA-256:** `2c9556edb0d5f36a06ec566a3fae034bb99b237199b5fadf5cc9e2a57c3c33d8`
- **Verification:** **CLEAN PASS** — `python -W error verify_bayesian_mediation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BayesianMediationMicrobiome.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering matrix-bilinear NIE decomposition, transitivity/antisymmetry, Total=NDE+NIE, and X = Lambda*M projection
- Formalized 20 Init-only Lean 4.36.0 theorems including nie_decomp_bilinear, nie_antisym, and nie_transitive (ALL_ZERO_BAD)
