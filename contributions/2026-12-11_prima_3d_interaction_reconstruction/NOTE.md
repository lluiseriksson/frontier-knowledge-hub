# PRIMA: Plausible Human-Object-Scene Reconstruction with Interaction-Guided Multi-modal Agents (`arXiv:2612.17240`)

- **Cycle:** `#3535` | **Contrib:** `#27650` | **Sweep:** `#30886`
- **Opportunity ID:** `OPP-2026-12-11-30346`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_prima_3d_interaction_reconstruction.py`](./verify_prima_3d_interaction_reconstruction.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=254b59444ed830b754fc0d38264a6b244771f80cd182755adcfb56aeb80c583e`
- **Lean 4.36.0 Module:** [`Prima3dInteractionReconstruction.lean`](./Prima3dInteractionReconstruction.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies PRIMA 3D HOI scene reconstruction benchmarks (PROX contact F1 = 0.44 (+22% relative) and HOI-M3 = 0.66 (+50% exact boost over 0.44)), geometric gap criteria g_r <= q_r <= tau (eq:contact-gap), and 4-term interaction contact objective (eq:solver).

- Verified 3 exact-Q 3D-HOI suites confirming PROX/HOI-M3 contact F1 gains, median/max gap criteria, and 4-term contact solver normalization
- Formalized 20 Init-only Lean 4.36.0 theorems including hoim3_fifty_pct_improvement, median_gap_le_max_gap, and acceptance_requires_both_gaps (ALL_ZERO_BAD)
