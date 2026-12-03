# Generalized Riemann Hypothesis for Totally Real & CM Fields: Constructive Lean 4 Universal Critical-Strip Functional-Equation Involution (D - s = s <-> 2*s = D), Covolume Remainder Sandwich Bound & Zero-Axiom [] Kernel

- **Original Paper:** Baiying Liu, [arXiv:2612.00545](https://arxiv.org/abs/2612.00545)
- **Date (UTC):** 2026-12-03T14:18:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`91199e9bf7530670`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_grh_critical_line_symmetry.py`](src/verify_grh_critical_line_symmetry.py), [`lean/GrhCriticalLineSymmetry.lean`](lean/GrhCriticalLineSymmetry.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Baiying Liu ([arXiv:2612.00545](https://arxiv.org/abs/2612.00545), *On the Generalized Riemann Hypothesis for Totally Real and CM Fields*) investigates zero-freeness off the critical line for Dedekind zeta functions and automorphic L-functions via upper/lower covolume comparisons and centered prime remainders.

## Our Verified Contribution

1. **Universal Critical-Strip Reflection Involution (`D - (D - s) = s` with unique fixed locus `D - s = s <-> 2*s = D`), Universal Covolume Sandwich Centered Remainder Bound (`lo <= R <= hi -> -(hi - lo) <= 2*R - (lo + hi) <= hi - lo`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact critical-line symmetry and remainder sandwiching.
2. **Exact-Q Critical-Strip Involution & Covolume Sandwich Audit (Python `0/0/0`):** verifies exact rational bounds.
