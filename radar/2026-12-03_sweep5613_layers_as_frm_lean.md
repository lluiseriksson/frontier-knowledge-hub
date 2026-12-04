# Sweep #5613 — LayersAsFrames: Image Layer Decomposition as Video Generation: Constructive Lean 4 Universal Layer-Frame Pixel Conservation proving decomposing a `hw >= 1` image into `nFg >= 1` foreground layers plus `1` background canvas yields `(nFg + 1) * hw = nFg * hw + hw` total synthesized RGBA pixels strictly exceeding a single flat image (`arXiv:2612.06004`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Raghudeep Gadde, Manushree Vasu, Varun Jampani, Deepti Ghadiyaram ([arXiv:2612.06004](https://arxiv.org/abs/2612.06004))
- **Contribution:** `contributions/2026-12-04_layers-as-frm-lean` (#5449)
- **Verification:** Python `0/0/0` (`28fac5e5de2cc23a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Layer-Frame Pixel Conservation proving decomposing a `hw >= 1` image into `nFg >= 1` foreground layers plus `1` background canvas yields `(nFg + 1) * hw = nFg * hw + hw` total synthesized RGBA pixels strictly exceeding a single flat image (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (LayersAsFrames RGBA Layer-Stack to Video-Frame Conservation) (`0/0/0`):** exact arithmetic audit (`28fac5e5de2cc23a`).
