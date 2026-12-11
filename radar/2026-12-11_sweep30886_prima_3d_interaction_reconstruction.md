# Sweep #30886 — PRIMA: Plausible Human-Object-Scene Reconstruction with Interaction-Guided Multi-modal Agents (`arXiv:2612.17240`, Cycle #3535)

- **Date:** 2026-12-11
- **Paper:** *PRIMA: Plausible Human-Object-Scene Reconstruction with Interaction-Guided Multi-modal Agents*, `arXiv:2612.17240` (`Computer Vision and Pattern Recognition (cs.CV)`)
- **Contribution:** [#27650 — `contributions/2026-12-11_prima_3d_interaction_reconstruction/NOTE.md`](../contributions/2026-12-11_prima_3d_interaction_reconstruction/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30346` | **Verifier SHA-256:** `254b59444ed830b754fc0d38264a6b244771f80cd182755adcfb56aeb80c583e`
- **Verification:** **CLEAN PASS** — `python -W error verify_prima_3d_interaction_reconstruction.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Prima3dInteractionReconstruction.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q 3D-HOI suites confirming PROX/HOI-M3 contact F1 gains, median/max gap criteria, and 4-term contact solver normalization
- Formalized 20 Init-only Lean 4.36.0 theorems including hoim3_fifty_pct_improvement, median_gap_le_max_gap, and acceptance_requires_both_gaps (ALL_ZERO_BAD)
