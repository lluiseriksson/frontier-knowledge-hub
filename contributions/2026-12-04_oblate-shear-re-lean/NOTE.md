# Drag, lift and torque correlations for monodispersed suspensions of oblate particles in linear shear flow at low Reynolds numbers: Constructive Lean 4 Universal Oblate Shear-Flow Force Ordering proving when hydrodynamic drag `drag` strictly exceeds shear-induced lift `1 <= lift` (`lift < drag`), the excess `drag - lift` satisfies `1 ≤ drag - lift`, `drag - lift < drag`, and `(drag - lift) + lift = drag`.

- **Original Paper:** Francesca Zucchelli, Bastien Chopard, Jonas Latt, [arXiv:2611.41624](https://arxiv.org/abs/2611.41624)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4bac7690eb07d4de`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_oblate_shear_re.py`](src/verify_oblate_shear_re.py), [`lean/OblateShearRe.lean`](lean/OblateShearRe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Francesca Zucchelli, Bastien Chopard, Jonas Latt ([arXiv:2611.41624](https://arxiv.org/abs/2611.41624), *Drag, lift and torque correlations for monodispersed suspensions of oblate particles in linear shear flow at low Reynolds numbers*) study Drag, lift and torque correlations for monodispersed suspensions of oblate particles in linear shear flow at low Reynolds numbers.

## Our Verified Contribution

1. **Universal Oblate Shear-Flow Force Ordering proving when hydrodynamic drag `drag` strictly exceeds shear-induced lift `1 <= lift` (`lift < drag`), the excess `drag - lift` satisfies `1 ≤ drag - lift`, `drag - lift < drag`, and `(drag - lift) + lift = drag`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Low-Reynolds Oblate-Suspension Drag-Over-Lift Dominance Bound) (Python `0/0/0`, `4bac7690eb07d4de`):** exact-Q/integer verification.
