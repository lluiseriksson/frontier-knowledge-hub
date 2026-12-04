# TransLayers: Video Layered Depth Recovery in Transparent Scenes: Constructive Lean 4 Universal layered-depth ordering proving strict front-to-back transparency separation (`zFront < zMid` and `zMid < zBack`) guarantees positive total depth span `zFront + 2 <= zBack` (`zFront < zBack` and `(zBack - zFront) = (zBack - zMid) + (zMid - zFront)`)

- **Original Paper:** Jiyuan Hu, Mingwei Li, Zongxin Yang, Yi Yang, [arXiv:2612.01792](https://arxiv.org/abs/2612.01792)
- **Date (UTC):** 2026-12-04T09:44:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7132e38167c9f2b8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_translayers_depth_ord.py`](src/verify_translayers_depth_ord.py), [`lean/TranslayersDepthOrd.lean`](lean/TranslayersDepthOrd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiyuan Hu, Mingwei Li, Zongxin Yang, Yi Yang ([arXiv:2612.01792](https://arxiv.org/abs/2612.01792), *TransLayers: Video Layered Depth Recovery in Transparent Scenes*) study TransLayers: Video Layered Depth Recovery in Transparent Scenes.

## Our Verified Contribution

1. **Universal layered-depth ordering proving strict front-to-back transparency separation (`zFront < zMid` and `zMid < zBack`) guarantees positive total depth span `zFront + 2 <= zBack` (`zFront < zBack` and `(zBack - zFront) = (zBack - zMid) + (zMid - zFront)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TransLayers Transparent-Scene Layered-Depth Transitivity) (Python `0/0/0`, `7132e38167c9f2b8`):** exact-Q/integer verification.
