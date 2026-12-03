# Lp Brunn--Minkowski Theory for Fuchsian Convex Bodies: Constructive Lean 4 Universal Lorentzian Reversed Cauchy--Schwarz Identity, Universal Fuchsian Reversed Minkowski Superadditivity & Zero-Axiom [] Timelike Kernel

- **Original Paper:** Li Chen, Qiang Tu, [arXiv:2612.03924](https://arxiv.org/abs/2612.03924)
- **Date (UTC):** 2026-12-03T12:59:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`46784b8330aec87b`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_fuchsian_reversed_bm.py`](src/verify_fuchsian_reversed_bm.py), [`lean/FuchsianReversedBm.lean`](lean/FuchsianReversedBm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Li Chen and Qiang Tu ([arXiv:2612.03924](https://arxiv.org/abs/2612.03924), *Lp Brunn-Minkowski theory for Fuchsian convex bodies*) establish a reversed Lp Brunn--Minkowski theory and solve the smooth Lp Minkowski problem for Fuchsian convex bodies in Minkowski space.

## Our Verified Contribution

1. **Universal Lorentzian Reversed Cauchy--Schwarz Identity `(t1*t2 - x1*x2)^2 - (t1^2 - x1^2)*(t2^2 - x2^2) = (t1*x2 - t2*x1)^2 >= 0`, Universal Fuchsian Reversed Minkowski Superadditivity `(a + b)^2 <= (t1 + t2)^2 - (x1 + x2)^2` & Zero-Axiom `[]` Timelike `(5,3)+(13,5)` (`260 > 256`) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact algebraic engine of reversed Brunn--Minkowski in Minkowski spacetime.
2. **Timelike `(5,3)+(13,5)` Reversed Cauchy--Schwarz Gap (`196`) & Collinear Equality (`144`) Audit (Python `0/0/0`):** certifies exact Lorentzian superadditivity.
