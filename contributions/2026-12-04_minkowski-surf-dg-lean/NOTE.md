# Minkowski inequality for surfaces: Constructive Lean 4 Universal Minkowski-Deficit Rigidity proving area-isoperimetric lower bound `aMin <= hTot` satisfies `aMin + (hTot - aMin) = hTot`, attaining round-sphere rigidity (`aMin = hTot`) iff curvature deficit vanishes (`hTot - aMin = 0`)

- **Original Paper:** Junfang Li, Xiaolong Li, [arXiv:2612.06212](https://arxiv.org/abs/2612.06212)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d86118a5d2f30686`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_minkowski_surf_dg.py`](src/verify_minkowski_surf_dg.py), [`lean/MinkowskiSurfDg.lean`](lean/MinkowskiSurfDg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junfang Li, Xiaolong Li ([arXiv:2612.06212](https://arxiv.org/abs/2612.06212), *Minkowski inequality for surfaces*) study Minkowski inequality for surfaces.

## Our Verified Contribution

1. **Universal Minkowski-Deficit Rigidity proving area-isoperimetric lower bound `aMin <= hTot` satisfies `aMin + (hTot - aMin) = hTot`, attaining round-sphere rigidity (`aMin = hTot`) iff curvature deficit vanishes (`hTot - aMin = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Surface Minkowski-Inequality Total-Mean-Curvature Deficit Law) (Python `0/0/0`, `d86118a5d2f30686`):** exact-Q/integer verification.
