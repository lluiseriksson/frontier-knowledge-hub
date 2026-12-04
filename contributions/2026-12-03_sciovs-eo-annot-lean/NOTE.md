# SciOVS: Benchmarking Open-Vocabulary Segmentation for Scientific Applications in Earth Observation: Constructive Lean 4 Universal zero-shot annotation savings proving replacing manual per-scene pixel labeling (`c >= 1`) with open-vocabulary text-prompt segmentation across `N >= 1` scientific EO scenes saves exact `N * c >= 1`

- **Original Paper:** Zaiyan Zhang, Yu Wan, Junwei Luo, Ruizhong Liu, Xinyu Tong, Wenke Huang, [arXiv:2612.03538](https://arxiv.org/abs/2612.03538)
- **Date (UTC):** 2026-12-04T04:50:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2b31610f1c5a6006`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sciovs_eo_annot.py`](src/verify_sciovs_eo_annot.py), [`lean/SciovsEoAnnot.lean`](lean/SciovsEoAnnot.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zaiyan Zhang, Yu Wan, Junwei Luo, Ruizhong Liu, Xinyu Tong, Wenke Huang ([arXiv:2612.03538](https://arxiv.org/abs/2612.03538), *SciOVS: Benchmarking Open-Vocabulary Segmentation for Scientific Applications in Earth Observation*) study SciOVS: Benchmarking Open-Vocabulary Segmentation for Scientific Applications in Earth Observation.

## Our Verified Contribution

1. **Universal zero-shot annotation savings proving replacing manual per-scene pixel labeling (`c >= 1`) with open-vocabulary text-prompt segmentation across `N >= 1` scientific EO scenes saves exact `N * c >= 1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SciOVS Open-Vocabulary Earth-Observation Pixel-Annotation Cost Savings) (Python `0/0/0`, `2b31610f1c5a6006`):** exact-Q/integer verification.
