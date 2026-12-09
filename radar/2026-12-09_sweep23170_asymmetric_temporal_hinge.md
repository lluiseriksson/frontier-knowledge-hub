# Sweep #23170 — Asymmetric Temporal Modulation Distillation for Streaming Multi-Frame Infrared Small Target Detection (`arXiv:2612.10663`, Cycle #2494)

- **Date:** 2026-12-09
- **Paper:** *Asymmetric Temporal Modulation Distillation for Streaming Multi-Frame Infrared Small Target Detection*, `arXiv:2612.10663` (`Asymmetric Temporal Knowledge Distillation & Hinge Decompositions (cs.CV, cs.AI)`)
- **Contribution:** [#20999 — `contributions/2026-12-09_asymmetric_temporal_hinge/NOTE.md`](../contributions/2026-12-09_asymmetric_temporal_hinge/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22696` | **Verifier SHA-256:** `c387dd8c807a4d8eff963be9ea2c4c435442c04c354a60cf7b56a1987378ba24`
- **Verification:** **CLEAN PASS** — `python -W error verify_asymmetric_temporal_hinge.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AsymmetricTemporalHinge.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q asymmetric positive/negative hinge decomposition, fg/bg temporal modulation losses, and student composite loss checks
- Formalized 20 Init-only Lean 4.36.0 theorems including pos_sub_neg_hinge_id, pos_neg_hinge_orthog, and fg_sub_bg_exact (ALL_ZERO_BAD)
