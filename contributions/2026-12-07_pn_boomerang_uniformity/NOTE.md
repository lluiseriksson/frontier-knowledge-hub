# Cycle 1415 — Polynomials with Low Boomerang Uniformity from PN Functions

- **arXiv ID**: `2612.06378` (`math.NT`, `cs.IT`, `math.IT`)
- **Authors**: Namhun Koo, Soonhak Kwon, Minwoo Ko, Byunguk Kim
- **Title**: *Polynomials with Low Boomerang Uniformity from PN Functions*

## Key Mathematical Structure
1. **Cyclotomic Quadratic Character Intersection (`lem:Sset num of elts`)**: Over finite fields `\mathbb{F}_q` with `q \equiv 3 \pmod 4`, the sets `S_{ij}(a) = \{x \in \mathbb{F}_q : \chi(x) = (-1)^i, \chi(x+a) = (-1)^j\}` satisfy `#S_{00}(1) = #S_{11}(1) = (q - 3)/4` (`Dic35`).
2. **Low Boomerang Uniformity (`BU_theorem`)**: For `F(x) = f(x)(1 + \chi(x))` built from an even PN function `f` (`f(0) = 0`), the boomerang uniformity satisfies `\beta_F \le 2` via disjoint quadratic-residue partitioning of `(y, y + a)`.
3. **Local-APN Differential Uniformity (`DU_theorem`)**: For every nonzero `a, b \in \mathbb{F}_q^\times`, `\delta_F(a, b) \le 2`, while `\delta_F(a, 0) = (q + 1)/4`, giving differential uniformity `\delta_F = (q + 1)/4` and non-zero difference APN-like control.

## Exact & Lean Verification Artifacts
- Exact Python verifier (`F_q` exhaustion for `q = 7, 11, 19`, zero float): [verify_pn_boomerang_uniformity.py](verify_pn_boomerang_uniformity.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [PNBoomerangUniformity.lean](lean/PNBoomerangUniformity.lean)
