# Sweep #4082 — Stereo Geometry Transformer: Constructive Lean 4 Universal stereo-triangulation monotonicity proving at fixed focal-baseline `fB = z1 * d1 = z2 * d2` with strictly larger disparity (`d1 < d2`, `1 <= z1`), closer points have strictly smaller depth (`z2 < z1` whenever `z2 * d2 = z1 * d1` and `d1 < d2` and `1 <= z2`) (`arXiv:2612.01501`)

- **Date (UTC):** 2026-12-04T09:45:10Z
- **Original author(s):** Junpeng Jing, Yihan Wang, Zhelun Shen, Rolandos Alexandros Potamias, Stefanos Zafeiriou, Jiankang Deng ([arXiv:2612.01501](https://arxiv.org/abs/2612.01501))
- **Contribution:** `contributions/2026-12-04_stereo-geom-disp-lean` (#3982)
- **Verification:** Python `0/0/0` (`585619607dfbe872`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal stereo-triangulation monotonicity proving at fixed focal-baseline `fB = z1 * d1 = z2 * d2` with strictly larger disparity (`d1 < d2`, `1 <= z1`), closer points have strictly smaller depth (`z2 < z1` whenever `z2 * d2 = z1 * d1` and `d1 < d2` and `1 <= z2`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Stereo Geometry Transformer Disparity-Depth Product Conservation) (`0/0/0`):** exact arithmetic audit (`585619607dfbe872`).
