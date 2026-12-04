# R$^3$-Seg: Relate, Refine, and Retrospect for Open-Vocabulary Road-Scene Segmentation: Constructive Lean 4 Universal Open-Vocabulary Road-Mask Conservation proving base-vocabulary road pixels `pBase` plus open-vocabulary novel-class pixels `pNov` (`pBase + pNov = pTot`) satisfy `pBase <= pTot ∧ pTot - pBase = pNov`

- **Original Paper:** Dianyu Yin, Guanxi Fu, Mengfan Liu, Xuefei Yu, Hesheng Wang, [arXiv:2612.05079](https://arxiv.org/abs/2612.05079)
- **Date (UTC):** 2026-12-04T19:00:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d1d3420653402ae8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_r3seg_road_ov.py`](src/verify_r3seg_road_ov.py), [`lean/R3segRoadOv.lean`](lean/R3segRoadOv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dianyu Yin, Guanxi Fu, Mengfan Liu, Xuefei Yu, Hesheng Wang ([arXiv:2612.05079](https://arxiv.org/abs/2612.05079), *R$^3$-Seg: Relate, Refine, and Retrospect for Open-Vocabulary Road-Scene Segmentation*) study R$^3$-Seg: Relate, Refine, and Retrospect for Open-Vocabulary Road-Scene Segmentation.

## Our Verified Contribution

1. **Universal Open-Vocabulary Road-Mask Conservation proving base-vocabulary road pixels `pBase` plus open-vocabulary novel-class pixels `pNov` (`pBase + pNov = pTot`) satisfy `pBase <= pTot ∧ pTot - pBase = pNov` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (R3-Seg Open-Vocabulary Road-Scene Base-vs-Novel Pixel Conservation) (Python `0/0/0`, `d1d3420653402ae8`):** exact-Q/integer verification.
