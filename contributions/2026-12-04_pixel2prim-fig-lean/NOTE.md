# Pixel2Primitives: Geometry-Aware Reconstruction of Editable Scientific Figures: Constructive Lean 4 Universal Editable-Primitive Partition Conservation proving decomposing a reconstructed scientific figure into geometric shapes `nGeo`, text boxes `nTxt`, and connectors/arrows `nArr` (`nGeo + nTxt + nArr = nPrim`) enforces `nGeo + nTxt <= nPrim ∧ nPrim - (nGeo + nTxt) = nArr`

- **Original Paper:** Jinhui Yin, Daozhu Dong, Yiqun Kou, Kehan HU, Baoxiang Du, Xu He, Danni Yang, Erfei Cui, Guanzhou Chen, Yuanqi Li, Yanwen Guo, Zhihang Zhong, Lei Yang, Hongjie Zhang, Qi Zhang, [arXiv:2612.05044](https://arxiv.org/abs/2612.05044)
- **Date (UTC):** 2026-12-04T19:00:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ec7caa9fa061232b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pixel2prim_fig.py`](src/verify_pixel2prim_fig.py), [`lean/Pixel2primFig.lean`](lean/Pixel2primFig.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jinhui Yin, Daozhu Dong, Yiqun Kou, Kehan HU, Baoxiang Du, Xu He, Danni Yang, Erfei Cui, Guanzhou Chen, Yuanqi Li, Yanwen Guo, Zhihang Zhong, Lei Yang, Hongjie Zhang, Qi Zhang ([arXiv:2612.05044](https://arxiv.org/abs/2612.05044), *Pixel2Primitives: Geometry-Aware Reconstruction of Editable Scientific Figures*) study Pixel2Primitives: Geometry-Aware Reconstruction of Editable Scientific Figures.

## Our Verified Contribution

1. **Universal Editable-Primitive Partition Conservation proving decomposing a reconstructed scientific figure into geometric shapes `nGeo`, text boxes `nTxt`, and connectors/arrows `nArr` (`nGeo + nTxt + nArr = nPrim`) enforces `nGeo + nTxt <= nPrim ∧ nPrim - (nGeo + nTxt) = nArr` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Pixel2Primitives Editable Scientific-Figure Vector-Primitive Decomposition) (Python `0/0/0`, `ec7caa9fa061232b`):** exact-Q/integer verification.
