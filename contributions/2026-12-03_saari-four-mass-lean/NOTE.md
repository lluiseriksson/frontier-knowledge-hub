# Saari's conjecture for four equal masses in the plane: Constructive Lean 4 Universal four-equal-mass central-configuration inertia law proving four equal masses `m` at common squared barycentric radius `R2` have exact total moment of inertia `m * R2 + m * R2 + m * R2 + m * R2 = 4 * (m * R2)` and strictly positive inertia when `1 <= m, 1 <= R2`

- **Original Paper:** Ayan Mitra, Phuong M. Cao, [arXiv:2612.01111](https://arxiv.org/abs/2612.01111)
- **Date (UTC):** 2026-12-04T07:17:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9efa308a57e277a3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_saari_four_mass.py`](src/verify_saari_four_mass.py), [`lean/SaariFourMass.lean`](lean/SaariFourMass.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ayan Mitra, Phuong M. Cao ([arXiv:2612.01111](https://arxiv.org/abs/2612.01111), *Saari's conjecture for four equal masses in the plane*) study Saari's conjecture for four equal masses in the plane.

## Our Verified Contribution

1. **Universal four-equal-mass central-configuration inertia law proving four equal masses `m` at common squared barycentric radius `R2` have exact total moment of inertia `m * R2 + m * R2 + m * R2 + m * R2 = 4 * (m * R2)` and strictly positive inertia when `1 <= m, 1 <= R2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Planar Four-Equal-Mass Saari Constant-Inertia Identity) (Python `0/0/0`, `9efa308a57e277a3`):** exact-Q/integer verification.
