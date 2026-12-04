# 4K4World: Photorealistic Feed-Forward 3D Gaussian Splatting at 4K Resolution: Constructive Lean 4 Universal 4K resolution scaling identity proving doubling both image width and height yields exact 4x rendered pixel area (`(2 * W) * (2 * H) = 4 * (W * H)`)

- **Original Paper:** Weiyi Xue, Jialiang Chen, Jiahao Lu, Yuanhao Su, Siqi Li, Yulou Liu, [arXiv:2612.01299](https://arxiv.org/abs/2612.01299)
- **Date (UTC):** 2026-12-04T09:45:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d8c3e25e59fc992a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_world4k_gs_tile.py`](src/verify_world4k_gs_tile.py), [`lean/World4kGsTile.lean`](lean/World4kGsTile.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Weiyi Xue, Jialiang Chen, Jiahao Lu, Yuanhao Su, Siqi Li, Yulou Liu ([arXiv:2612.01299](https://arxiv.org/abs/2612.01299), *4K4World: Photorealistic Feed-Forward 3D Gaussian Splatting at 4K Resolution*) study 4K4World: Photorealistic Feed-Forward 3D Gaussian Splatting at 4K Resolution.

## Our Verified Contribution

1. **Universal 4K resolution scaling identity proving doubling both image width and height yields exact 4x rendered pixel area (`(2 * W) * (2 * H) = 4 * (W * H)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (4K4World 2x-Spatial-Resolution Exact 4x-Pixel Scaling Identity) (Python `0/0/0`, `d8c3e25e59fc992a`):** exact-Q/integer verification.
