# Trading Width for Depth: Exact and Approximate Serialization of Shallow Neural Networks into Deep Narrow Networks, with an Extension to Convolutional Architectures: Constructive Lean 4 Universal Serialization Unit Conservation proving factoring shallow width `W = k * w` into `k >= 2` serialized blocks of narrow width `w >= 1` strictly shrinks active width `w < W` while conserving total serialized units `k * w = W`

- **Original Paper:** Julian Stier, [arXiv:2612.05557](https://arxiv.org/abs/2612.05557)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`973c87eb7db8b503`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_width_depth_ser.py`](src/verify_width_depth_ser.py), [`lean/WidthDepthSer.lean`](lean/WidthDepthSer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Julian Stier ([arXiv:2612.05557](https://arxiv.org/abs/2612.05557), *Trading Width for Depth: Exact and Approximate Serialization of Shallow Neural Networks into Deep Narrow Networks, with an Extension to Convolutional Architectures*) study Trading Width for Depth: Exact and Approximate Serialization of Shallow Neural Networks into Deep Narrow Networks, with an Extension to Convolutional Architectures.

## Our Verified Contribution

1. **Universal Serialization Unit Conservation proving factoring shallow width `W = k * w` into `k >= 2` serialized blocks of narrow width `w >= 1` strictly shrinks active width `w < W` while conserving total serialized units `k * w = W` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Width-for-Depth Shallow-to-Deep Network Serialization Conservation) (Python `0/0/0`, `973c87eb7db8b503`):** exact-Q/integer verification.
