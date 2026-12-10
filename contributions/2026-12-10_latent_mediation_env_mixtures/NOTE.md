# On the legitimacy of causal mediation analysis for environmental mixtures using latent exposure models (`arXiv:2612.09334`)

- **Cycle:** `#2999` | **Contrib:** `#24144` | **Sweep:** `#26790`
- **Opportunity ID:** `OPP-2026-12-10-26695`
- **Domain:** `Statistical Methodology & Environmental Epidemiology (stat.ME; stat.AP)`
- **Python Verifier (`-W error`):** [`verify_latent_mediation.py`](./verify_latent_mediation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f65077d004f54da635f99e84d6cdc996d16ae1641ef61335802c1f50c377ecf3`
- **Lean 4.36.0 Module:** [`LatentMediationEnvMixtures.lean`](./LatentMediationEnvMixtures.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies orthogonal complement projector P_perp = I - u u^T/||u||^2 idempotence and col(Lambda) annihilation eq:projected-cov-restriction, latent factor L cancellation in P_perp X eq:linear-model, and counterfactual TE = NDE + NIE eq:effects.

- Verified 3 exact-Q suites covering 3x3 orthogonal projection onto col(Lambda)^perp, latent exposure annihilation, and counterfactual TE decomposition
- Formalized 20 Init-only Lean 4.36.0 theorems including projector_annihilates_vec_x, factor_model_projected_invariant, and projector_idempotent_2d_00 (ALL_ZERO_BAD)
