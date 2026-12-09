# Asymmetric Temporal Modulation Distillation for Streaming Multi-Frame Infrared Small Target Detection (`arXiv:2612.10663`)

- **Cycle:** `#2494` | **Contrib:** `#20999` | **Sweep:** `#23170`
- **Opportunity ID:** `OPP-2026-12-09-22696`
- **Domain:** `Asymmetric Temporal Knowledge Distillation & Hinge Decompositions (cs.CV, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_asymmetric_temporal_hinge.py`](./verify_asymmetric_temporal_hinge.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c387dd8c807a4d8eff963be9ea2c4c435442c04c354a60cf7b56a1987378ba24`
- **Lean 4.36.0 Module:** [`lean/AsymmetricTemporalHinge.lean`](./lean/AsymmetricTemporalHinge.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies asymmetric hinge splitting [x]_+ - [-x]_+ = x, orthogonal complementarity [x]_+ * [-x]_+ = 0, and composite student loss bounds.

- Verified 3 exact-Q asymmetric positive/negative hinge decomposition, fg/bg temporal modulation losses, and student composite loss checks
- Formalized 20 Init-only Lean 4.36.0 theorems including pos_sub_neg_hinge_id, pos_neg_hinge_orthog, and fg_sub_bg_exact (ALL_ZERO_BAD)
