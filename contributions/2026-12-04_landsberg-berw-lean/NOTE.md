# The Landsberg-Berwald problem on open manifolds: Constructive Lean 4 Universal Landsberg-Berwald Gap Identity proving curvature invariants `(cL, cB)` satisfy `min cL cB + Int.natAbs ((cL : Int) - (cB : Int)) = max cL cB`, reducing to the Berwald class iff deviation vanishes (`cL = cB`)

- **Original Paper:** Zhuoqi Li, Jianyu Mao, Linfeng Zhou, [arXiv:2612.05320](https://arxiv.org/abs/2612.05320)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`082e740d0282c225`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_landsberg_berw.py`](src/verify_landsberg_berw.py), [`lean/LandsbergBerw.lean`](lean/LandsbergBerw.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhuoqi Li, Jianyu Mao, Linfeng Zhou ([arXiv:2612.05320](https://arxiv.org/abs/2612.05320), *The Landsberg-Berwald problem on open manifolds*) study The Landsberg-Berwald problem on open manifolds.

## Our Verified Contribution

1. **Universal Landsberg-Berwald Gap Identity proving curvature invariants `(cL, cB)` satisfy `min cL cB + Int.natAbs ((cL : Int) - (cB : Int)) = max cL cB`, reducing to the Berwald class iff deviation vanishes (`cL = cB`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Open-Manifold Landsberg-Berwald Curvature-Deviation Identity) (Python `0/0/0`, `082e740d0282c225`):** exact-Q/integer verification.
