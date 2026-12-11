# Understanding and Harnessing Latent Knowledge in Large Foundation Models (`arXiv:2612.17246`)

- **Cycle:** `#3529` | **Contrib:** `#27644` | **Sweep:** `#30880`
- **Opportunity ID:** `OPP-2026-12-11-30340`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_latent_knowledge_foundation_models.py`](./verify_latent_knowledge_foundation_models.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e9c796647aa0d737a40b376290b3fd4467b94b45a267438ffb5ce9bbf76c7cfe`
- **Lean 4.36.0 Module:** [`LatentKnowledgeFoundationModels.lean`](./LatentKnowledgeFoundationModels.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies latent-vs-expressed knowledge decomposition (P_latent <= P_probe separating true unexpressed knowledge from blind prior shortcuts), three-source donor/cue/readout attribution balance, visual reliance delta, and paraphrase fragility bounds.

- Verified 3 exact-Q LFM-interpretability suites confirming expressed/probed contingency bounds, donor attribution split, and paraphrase fragility bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including knowledge_partition_total, mean_bounded_by_endpoints, and attribution_three_sources (ALL_ZERO_BAD)
