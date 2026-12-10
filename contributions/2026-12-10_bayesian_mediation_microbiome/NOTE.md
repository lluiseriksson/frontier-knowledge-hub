# Bayesian Mediation Analysis for Integrative Microbiome - Metabolome Networks with Latent Mediators and Uncertain Metabolite Annotation (`arXiv:2612.09344`)

- **Cycle:** `#2991` | **Contrib:** `#24136` | **Sweep:** `#26782`
- **Opportunity ID:** `OPP-2026-12-10-26687`
- **Domain:** `Statistics Applications & Microbiome Networks (stat.AP)`
- **Python Verifier (`-W error`):** [`verify_bayesian_mediation.py`](./verify_bayesian_mediation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2c9556edb0d5f36a06ec566a3fae034bb99b237199b5fadf5cc9e2a57c3c33d8`
- **Lean 4.36.0 Module:** [`BayesianMediationMicrobiome.lean`](./BayesianMediationMicrobiome.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies natural indirect effect pathwise decomposition eq:c4_agg_NIE_underlying / eq:c4_decomp_NIE_underlying, NIE antisymmetry and pathwise transitivity NIE(a,b)+NIE(b,c)=NIE(a,c), Total = NDE + NIE, and latent annotation projection eq:c4_annotation.

- Verified 3 exact-Q suites covering matrix-bilinear NIE decomposition, transitivity/antisymmetry, Total=NDE+NIE, and X = Lambda*M projection
- Formalized 20 Init-only Lean 4.36.0 theorems including nie_decomp_bilinear, nie_antisym, and nie_transitive (ALL_ZERO_BAD)
