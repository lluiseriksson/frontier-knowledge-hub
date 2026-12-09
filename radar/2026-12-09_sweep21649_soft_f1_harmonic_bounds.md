# Sweep #21649 — Ground3: Large Multimodal Model for Grounded Detection across Optical, SAR, and Text Modalities (`arXiv:2612.11050`, Cycle #2307)

- **Date:** 2026-12-09
- **Paper:** *Ground3: Large Multimodal Model for Grounded Detection across Optical, SAR, and Text Modalities*, `arXiv:2612.11050` (`Optical-SAR Multimodal Detection & Soft-F1 Metrics (cs.CV)`)
- **Contribution:** [#19653 — `contributions/2026-12-09_soft_f1_harmonic_bounds/NOTE.md`](../contributions/2026-12-09_soft_f1_harmonic_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21679` | **Verifier SHA-256:** `67a0c255aaf6f631a2f574b03b840553eca34478240fa92755f6a2f90336c637`
- **Verification:** **CLEAN PASS** — `python -W error verify_soft_f1_harmonic_bounds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SoftF1HarmonicBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q soft-F1 precision-recall scores and normalized DIoU SAR matching weights
- Formalized 20 Init-only Lean 4.36.0 theorems including f1Gap_factored, f1_hm_le_am, and diouNum_le_two_dSq (ALL_ZERO_BAD)
