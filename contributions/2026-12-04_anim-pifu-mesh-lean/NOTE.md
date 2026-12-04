# Animatable-PIFu: Large-scale Latent Diffusion for Animatable Reconstruction of Clothed Humans from a Single Image: Constructive Lean 4 Universal LBS-vertex envelope proving blending two bone transforms bounded by `U` (`p1 <= U`, `p2 <= U`) under non-negative skinning weights `(w1, w2)` stays bounded by `(w1 + w2) * U` (`w1 * p1 + w2 * p2 <= (w1 + w2) * U`)

- **Original Paper:** Kennard Yanting Chan, Hui En Pang, [arXiv:2612.00627](https://arxiv.org/abs/2612.00627)
- **Date (UTC):** 2026-12-04T12:05:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d4e62e85e1c94c0a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_anim_pifu_mesh.py`](src/verify_anim_pifu_mesh.py), [`lean/AnimPifuMesh.lean`](lean/AnimPifuMesh.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kennard Yanting Chan, Hui En Pang ([arXiv:2612.00627](https://arxiv.org/abs/2612.00627), *Animatable-PIFu: Large-scale Latent Diffusion for Animatable Reconstruction of Clothed Humans from a Single Image*) study Animatable-PIFu: Large-scale Latent Diffusion for Animatable Reconstruction of Clothed Humans from a Single Image.

## Our Verified Contribution

1. **Universal LBS-vertex envelope proving blending two bone transforms bounded by `U` (`p1 <= U`, `p2 <= U`) under non-negative skinning weights `(w1, w2)` stays bounded by `(w1 + w2) * U` (`w1 * p1 + w2 * p2 <= (w1 + w2) * U`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Animatable-PIFu Linear-Blend Skinning Convex-Envelope Bound) (Python `0/0/0`, `d4e62e85e1c94c0a`):** exact-Q/integer verification.
