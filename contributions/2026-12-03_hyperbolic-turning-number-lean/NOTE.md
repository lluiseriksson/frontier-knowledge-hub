# Turning Number Recovery via Hyperbolic Development: Constructive Lean 4 Universal Nearest-Integer Turning-Number Uniqueness (|err| < 1/2), Universal SO(2,1) Hyperbolic-Boundary Rotation Invariance & Zero-Axiom [] Kernel

- **Original Paper:** Wentao Dou, [arXiv:2612.03909](https://arxiv.org/abs/2612.03909)
- **Date (UTC):** 2026-12-03T14:18:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0caa685f07b85cf8`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_hyperbolic_turning_number.py`](src/verify_hyperbolic_turning_number.py), [`lean/HyperbolicTurningNumber.lean`](lean/HyperbolicTurningNumber.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wentao Dou ([arXiv:2612.03909](https://arxiv.org/abs/2612.03909), *Recovering the turning number of a planar closed curve via hyperbolic development*) recovers the turning number of C^{1,alpha} planar curves from signature coefficients via Cartan development in SO(2,1) and nearest-integer rounding.

## Our Verified Contribution

1. **Universal Nearest-Integer Turning-Number Uniqueness (`|2*(y - k1*D)| < D ∧ |2*(y - k2*D)| < D -> k1 = k2`), Universal `SO(2,1)` Boundary-Cone Rotation Invariance (`(cx - sy)^2 + (sx + cy)^2 - (Dz)^2 = D^2*(x^2 + y^2 - z^2)`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively unique turning-number rounding and exact `SO(2,1)` invariance.
2. **Exact-Q `(k=3, err=3/8)` Rounding & `(3,4,5)` Null-Cone Audit (Python `0/0/0`):** certifies exact turning-number recovery.
