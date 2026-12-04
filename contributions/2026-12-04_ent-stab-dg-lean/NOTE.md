# A comparison of high order entropy stable discontinuous Galerkin methods for compressible flows: Constructive Lean 4 Universal Two-Step Discrete Entropy Stability proving non-increasing semi-discrete DG entropy `e2 <= e1 <= e0` enforces global stability `e2 <= e0` with exact cumulative entropy dissipation `(e0 - e1) + (e1 - e2) = e0 - e2`

- **Original Paper:** Raymond Park, Jesse Chan, [arXiv:2612.05951](https://arxiv.org/abs/2612.05951)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`96ec1484ef065b5f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ent_stab_dg.py`](src/verify_ent_stab_dg.py), [`lean/EntStabDg.lean`](lean/EntStabDg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Raymond Park, Jesse Chan ([arXiv:2612.05951](https://arxiv.org/abs/2612.05951), *A comparison of high order entropy stable discontinuous Galerkin methods for compressible flows*) study A comparison of high order entropy stable discontinuous Galerkin methods for compressible flows.

## Our Verified Contribution

1. **Universal Two-Step Discrete Entropy Stability proving non-increasing semi-discrete DG entropy `e2 <= e1 <= e0` enforces global stability `e2 <= e0` with exact cumulative entropy dissipation `(e0 - e1) + (e1 - e2) = e0 - e2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (High-Order Entropy-Stable Discontinuous Galerkin Discrete Dissipation Telescoping) (Python `0/0/0`, `96ec1484ef065b5f`):** exact-Q/integer verification.
