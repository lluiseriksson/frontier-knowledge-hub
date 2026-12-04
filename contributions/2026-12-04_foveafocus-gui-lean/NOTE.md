# FoveaFocus: Foveated Width-and-Depth Visual Test-Time Scaling for GUI Grounding: Constructive Lean 4 Universal Width-Depth Compute Monotonicity proving reducing parallel foveation branches `w' <= w` and zoom refinement depth `d' <= d` under budget `w * d <= bMax` preserves feasibility `w' * d' <= bMax`

- **Original Paper:** Zihang Li, Kean Shi, Baobao Chang, [arXiv:2612.05094](https://arxiv.org/abs/2612.05094)
- **Date (UTC):** 2026-12-04T19:00:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c5339122903b05d3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_foveafocus_gui.py`](src/verify_foveafocus_gui.py), [`lean/FoveafocusGui.lean`](lean/FoveafocusGui.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zihang Li, Kean Shi, Baobao Chang ([arXiv:2612.05094](https://arxiv.org/abs/2612.05094), *FoveaFocus: Foveated Width-and-Depth Visual Test-Time Scaling for GUI Grounding*) study FoveaFocus: Foveated Width-and-Depth Visual Test-Time Scaling for GUI Grounding.

## Our Verified Contribution

1. **Universal Width-Depth Compute Monotonicity proving reducing parallel foveation branches `w' <= w` and zoom refinement depth `d' <= d` under budget `w * d <= bMax` preserves feasibility `w' * d' <= bMax` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FoveaFocus Width-and-Depth Visual Test-Time Scaling Budget Bound) (Python `0/0/0`, `c5339122903b05d3`):** exact-Q/integer verification.
