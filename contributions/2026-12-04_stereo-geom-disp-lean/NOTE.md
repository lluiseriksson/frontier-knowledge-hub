# Stereo Geometry Transformer: Constructive Lean 4 Universal stereo-triangulation monotonicity proving at fixed focal-baseline `fB = z1 * d1 = z2 * d2` with strictly larger disparity (`d1 < d2`, `1 <= z1`), closer points have strictly smaller depth (`z2 < z1` whenever `z2 * d2 = z1 * d1` and `d1 < d2` and `1 <= z2`)

- **Original Paper:** Junpeng Jing, Yihan Wang, Zhelun Shen, Rolandos Alexandros Potamias, Stefanos Zafeiriou, Jiankang Deng, [arXiv:2612.01501](https://arxiv.org/abs/2612.01501)
- **Date (UTC):** 2026-12-04T09:45:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`585619607dfbe872`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stereo_geom_disp.py`](src/verify_stereo_geom_disp.py), [`lean/StereoGeomDisp.lean`](lean/StereoGeomDisp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junpeng Jing, Yihan Wang, Zhelun Shen, Rolandos Alexandros Potamias, Stefanos Zafeiriou, Jiankang Deng ([arXiv:2612.01501](https://arxiv.org/abs/2612.01501), *Stereo Geometry Transformer*) study Stereo Geometry Transformer.

## Our Verified Contribution

1. **Universal stereo-triangulation monotonicity proving at fixed focal-baseline `fB = z1 * d1 = z2 * d2` with strictly larger disparity (`d1 < d2`, `1 <= z1`), closer points have strictly smaller depth (`z2 < z1` whenever `z2 * d2 = z1 * d1` and `d1 < d2` and `1 <= z2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Stereo Geometry Transformer Disparity-Depth Product Conservation) (Python `0/0/0`, `585619607dfbe872`):** exact-Q/integer verification.
