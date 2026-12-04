# FLASCHE: A Feedforward Location Activated Spike-based Computational-CAM Hardening Edge-processor Using Hierarchical Feature Extraction for Rapid On-Chip Learning and Inference: Constructive Lean 4 Universal multiplier-free hardware bound proving replacing an `m x n` MAC array (`m, n >= 1`) with 0-multiplier CAM lookup eliminates all `m * n >= 1` scalar multiplications

- **Original Paper:** Dongwhi Kim, Hyunki Rhim, Huiseong Choi, Sumin Kim, Joohwan Park, Choong Seon Hong, [arXiv:2612.02491](https://arxiv.org/abs/2612.02491)
- **Date (UTC):** 2026-12-04T04:50:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`60fcb7194874ba13`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_flasche_cam_nomul.py`](src/verify_flasche_cam_nomul.py), [`lean/FlascheCamNomul.lean`](lean/FlascheCamNomul.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dongwhi Kim, Hyunki Rhim, Huiseong Choi, Sumin Kim, Joohwan Park, Choong Seon Hong ([arXiv:2612.02491](https://arxiv.org/abs/2612.02491), *FLASCHE: A Feedforward Location Activated Spike-based Computational-CAM Hardening Edge-processor Using Hierarchical Feature Extraction for Rapid On-Chip Learning and Inference*) study FLASCHE: A Feedforward Location Activated Spike-based Computational-CAM Hardening Edge-processor Using Hierarchical Feature Extraction for Rapid On-Chip Learning and Inference.

## Our Verified Contribution

1. **Universal multiplier-free hardware bound proving replacing an `m x n` MAC array (`m, n >= 1`) with 0-multiplier CAM lookup eliminates all `m * n >= 1` scalar multiplications (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FLASCHE Spike-CAM Edge Processor Exact Multiplier-Elimination Bound) (Python `0/0/0`, `60fcb7194874ba13`):** exact-Q/integer verification.
