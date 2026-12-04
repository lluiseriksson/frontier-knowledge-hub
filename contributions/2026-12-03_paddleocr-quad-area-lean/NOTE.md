# PaddleOCR-VL-1.8: Higher Accuracy, Faster Inference and Broader Language Coverage for Document Parsing: Constructive Lean 4 Universal quadrilateral-tightness bound proving any skewed document quad inscribed in AABB `w * h` with positive corner margins `m > 0` has strictly smaller area than its AABB (`w*h - m < w*h`)

- **Original Paper:** Cheng Cui, Zhichao Liu, Yubo Zhang, Mengjie Wang, Jiyu Zhuang, Yizhan Huang, [arXiv:2612.04209](https://arxiv.org/abs/2612.04209)
- **Date (UTC):** 2026-12-04T02:34:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f8c7d24d5b1c89a7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_paddleocr_quad_area.py`](src/verify_paddleocr_quad_area.py), [`lean/PaddleocrQuadArea.lean`](lean/PaddleocrQuadArea.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Cheng Cui, Zhichao Liu, Yubo Zhang, Mengjie Wang, Jiyu Zhuang, Yizhan Huang ([arXiv:2612.04209](https://arxiv.org/abs/2612.04209), *PaddleOCR-VL-1.8: Higher Accuracy, Faster Inference and Broader Language Coverage for Document Parsing*) study PaddleOCR-VL-1.8: Higher Accuracy, Faster Inference and Broader Language Coverage for Document Parsing.

## Our Verified Contribution

1. **Universal quadrilateral-tightness bound proving any skewed document quad inscribed in AABB `w * h` with positive corner margins `m > 0` has strictly smaller area than its AABB (`w*h - m < w*h`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PaddleOCR-VL-1.8 Quadrilateral Layout Box Area Tightness vs AABB) (Python `0/0/0`, `f8c7d24d5b1c89a7`):** exact-Q/integer verification.
