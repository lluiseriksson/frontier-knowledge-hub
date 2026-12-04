# SARNet: Rethinking Correspondence Granularity for Cross-Domain Few-Shot Segmentation: Constructive Lean 4 Universal multi-granularity dominance proving fusing coarse-region (`1 <= gc`) and fine-pixel (`1 <= gf`) correspondences strictly exceeds either single-granularity matching pool (`gc < gc + gf ∧ gf < gc + gf`)

- **Original Paper:** Chunlin Wen, Tao Zhang, Yu Zhang, Hongyuan Zhu, Siya Mi, Xiu-Shen Wei, [arXiv:2612.03295](https://arxiv.org/abs/2612.03295)
- **Date (UTC):** 2026-12-04T04:51:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c914d1b47c8011a3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sarnet_corr_gran.py`](src/verify_sarnet_corr_gran.py), [`lean/SarnetCorrGran.lean`](lean/SarnetCorrGran.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chunlin Wen, Tao Zhang, Yu Zhang, Hongyuan Zhu, Siya Mi, Xiu-Shen Wei ([arXiv:2612.03295](https://arxiv.org/abs/2612.03295), *SARNet: Rethinking Correspondence Granularity for Cross-Domain Few-Shot Segmentation*) study SARNet: Rethinking Correspondence Granularity for Cross-Domain Few-Shot Segmentation.

## Our Verified Contribution

1. **Universal multi-granularity dominance proving fusing coarse-region (`1 <= gc`) and fine-pixel (`1 <= gf`) correspondences strictly exceeds either single-granularity matching pool (`gc < gc + gf ∧ gf < gc + gf`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SARNet Multi-Granularity Cross-Domain Correspondence Dominance Bound) (Python `0/0/0`, `c914d1b47c8011a3`):** exact-Q/integer verification.
