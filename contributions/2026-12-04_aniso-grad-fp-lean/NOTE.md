# Learning as an Anisotropic Fixed Point of Gradient-Induced Geometry: Depth Coarse-Graining, Weight-Activity Duality, and Stability of the Lifted Tensor: Constructive Lean 4 Universal Depth Coarse-Graining Bound proving grouping `1 <= lCoarse` coarse blocks each of depth `2 <= bBlk` strictly expands fine network depth `lCoarse < lCoarse * bBlk` with exact fine layer count `lCoarse * bBlk = lCoarse + lCoarse * (bBlk - 1)`.

- **Original Paper:** Claudio Nordio, [arXiv:2612.04632](https://arxiv.org/abs/2612.04632)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f5863733c5e0e385`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_aniso_grad_fp.py`](src/verify_aniso_grad_fp.py), [`lean/AnisoGradFp.lean`](lean/AnisoGradFp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Claudio Nordio ([arXiv:2612.04632](https://arxiv.org/abs/2612.04632), *Learning as an Anisotropic Fixed Point of Gradient-Induced Geometry: Depth Coarse-Graining, Weight-Activity Duality, and Stability of the Lifted Tensor*) study Learning as an Anisotropic Fixed Point of Gradient-Induced Geometry: Depth Coarse-Graining, Weight-Activity Duality, and Stability of the Lifted Tensor.

## Our Verified Contribution

1. **Universal Depth Coarse-Graining Bound proving grouping `1 <= lCoarse` coarse blocks each of depth `2 <= bBlk` strictly expands fine network depth `lCoarse < lCoarse * bBlk` with exact fine layer count `lCoarse * bBlk = lCoarse + lCoarse * (bBlk - 1)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Depth Coarse-Graining Block Contraction in Gradient-Induced Geometry) (Python `0/0/0`, `f5863733c5e0e385`):** exact-Q/integer verification.
