# Beyond Steering Vectors: Linear-to-Nonlinear Subspace Transformation for Inference-Time VLM Safety (`arXiv:2612.10652`)

- **Cycle:** `#2496` | **Contrib:** `#21001` | **Sweep:** `#23172`
- **Opportunity ID:** `OPP-2026-12-09-22698`
- **Domain:** `Inference-Time VLM Steering & Subspace Least-Squares Translation (cs.CR, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_subspace_translation_steering.py`](./verify_subspace_translation_steering.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fb6e46ce0a69d61e51558cc63e784fbc0cf25cb4200e8e4b42168910898fabc4`
- **Lean 4.36.0 Module:** [`lean/SubspaceTranslationSteering.lean`](./lean/SubspaceTranslationSteering.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies centroid least-squares orthogonal decomposition b* = mu_t - mu_m, linear-to-translation reduction at A = I, and interpolation scale monotonicity.

- Verified 3 exact-Q centroid least-squares decomposition, identity matrix reduction to translation steering, and strength-scaled steering checks
- Formalized 20 Init-only Lean 4.36.0 theorems including centroid_least_squares_identity, centroid_minimizer_attains, and steer_monotone_tau (ALL_ZERO_BAD)
