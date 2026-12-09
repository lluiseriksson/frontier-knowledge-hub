# Ground3: Large Multimodal Model for Grounded Detection across Optical, SAR, and Text Modalities (`arXiv:2612.11050`)

- **Cycle:** `#2307` | **Contrib:** `#19653` | **Sweep:** `#21649`
- **Opportunity ID:** `OPP-2026-12-09-21679`
- **Domain:** `Optical-SAR Multimodal Detection & Soft-F1 Metrics (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_soft_f1_harmonic_bounds.py`](./verify_soft_f1_harmonic_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=67a0c255aaf6f631a2f574b03b840553eca34478240fa92755f6a2f90336c637`
- **Lean 4.36.0 Module:** [`lean/SoftF1HarmonicBounds.lean`](./lean/SoftF1HarmonicBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies soft-F1 harmonic-arithmetic inequality 4*P*R <= (P + R)^2 with exact gap (P - R)^2 and DIoU matching score envelope.

- Verified 3 exact-Q soft-F1 precision-recall scores and normalized DIoU SAR matching weights
- Formalized 20 Init-only Lean 4.36.0 theorems including f1Gap_factored, f1_hm_le_am, and diouNum_le_two_dSq (ALL_ZERO_BAD)
