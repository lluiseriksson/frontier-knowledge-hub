# LayersAsFrames: Image Layer Decomposition as Video Generation: Constructive Lean 4 Universal Layer-Frame Pixel Conservation proving decomposing a `hw >= 1` image into `nFg >= 1` foreground layers plus `1` background canvas yields `(nFg + 1) * hw = nFg * hw + hw` total synthesized RGBA pixels strictly exceeding a single flat image

- **Original Paper:** Raghudeep Gadde, Manushree Vasu, Varun Jampani, Deepti Ghadiyaram, [arXiv:2612.06004](https://arxiv.org/abs/2612.06004)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`28fac5e5de2cc23a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_layers_as_frm.py`](src/verify_layers_as_frm.py), [`lean/LayersAsFrm.lean`](lean/LayersAsFrm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Raghudeep Gadde, Manushree Vasu, Varun Jampani, Deepti Ghadiyaram ([arXiv:2612.06004](https://arxiv.org/abs/2612.06004), *LayersAsFrames: Image Layer Decomposition as Video Generation*) study LayersAsFrames: Image Layer Decomposition as Video Generation.

## Our Verified Contribution

1. **Universal Layer-Frame Pixel Conservation proving decomposing a `hw >= 1` image into `nFg >= 1` foreground layers plus `1` background canvas yields `(nFg + 1) * hw = nFg * hw + hw` total synthesized RGBA pixels strictly exceeding a single flat image (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LayersAsFrames RGBA Layer-Stack to Video-Frame Conservation) (Python `0/0/0`, `28fac5e5de2cc23a`):** exact-Q/integer verification.
