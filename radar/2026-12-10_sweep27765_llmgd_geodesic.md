# Sweep #27765 — LLMGD: Compressing LLMs with Layerwise Geodesic Distances (`arXiv:2612.09079`, Cycle #3084)

- **Date:** 2026-12-10
- **Paper:** *LLMGD: Compressing LLMs with Layerwise Geodesic Distances*, `arXiv:2612.09079` (`Machine Learning (cs.LG)`)
- **Contribution:** [#24974 — `contributions/2026-12-10_llmgd_geodesic/NOTE.md`](../contributions/2026-12-10_llmgd_geodesic/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27670` | **Verifier SHA-256:** `ce15d1b3f1b9a2c949d395daa4884140a231a000865a0f6c74702b2cb4bf61ce`
- **Verification:** **CLEAN PASS** — `python -W error verify_llmgd_geodesic.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LLMGDGeodesic.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q spectral graph precision suites confirming L*1 = 0, exact edge-sum Dirichlet energy 67, and squared norm sandwich bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including theta_ones_eigenvector, norm_equivalence_lower_sq, and norm_equivalence_upper_sq (ALL_ZERO_BAD)
