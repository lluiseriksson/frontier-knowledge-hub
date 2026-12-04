# Asymmetric Query and Static Gallery Calibration for Frozen Composed Image Retrieval: Constructive Lean 4 Universal positive-slope affine score calibration rank invariance (`s1 < s2 <-> a*s1 + b < a*s2 + b` for `0 < a`) enabling static-gallery zero-reindex calibration

- **Original Paper:** Jiaxuan Li, Shijie Dong, Yao Liu, Zixiang Jin, Yuewei Xue, Weicong Li, [arXiv:2612.03666](https://arxiv.org/abs/2612.03666)
- **Date (UTC):** 2026-12-04T02:34:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`60c4341d811f38de`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cir_static_gallery.py`](src/verify_cir_static_gallery.py), [`lean/CirStaticGallery.lean`](lean/CirStaticGallery.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiaxuan Li, Shijie Dong, Yao Liu, Zixiang Jin, Yuewei Xue, Weicong Li ([arXiv:2612.03666](https://arxiv.org/abs/2612.03666), *Asymmetric Query and Static Gallery Calibration for Frozen Composed Image Retrieval*) study Asymmetric Query and Static Gallery Calibration for Frozen Composed Image Retrieval.

## Our Verified Contribution

1. **Universal positive-slope affine score calibration rank invariance (`s1 < s2 <-> a*s1 + b < a*s2 + b` for `0 < a`) enabling static-gallery zero-reindex calibration (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Asymmetric Composed Image Retrieval Affine Calibration Order Preservation) (Python `0/0/0`, `60c4341d811f38de`):** exact-Q/integer verification.
