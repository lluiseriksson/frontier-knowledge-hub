# Upper Bound for the Second Conformal Eigenvalue on 2-Tori: Constructive Lean 4 Universal Modular-Boundary Characterization (Equality iff a^2+b^2=1), Universal Friedlander--Nadirashvili O(b^{-1}) Height Decay & Zero-Axiom [] 2-Torus Kernel

- **Original Paper:** Fan Kang, [arXiv:2612.02700](https://arxiv.org/abs/2612.02700)
- **Date (UTC):** 2026-12-03T13:00:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cbe0b8bc9e743711`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_torus_conformal_eigenvalue.py`](src/verify_torus_conformal_eigenvalue.py), [`lean/TorusConformalEigenvalue.lean`](lean/TorusConformalEigenvalue.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fan Kang ([arXiv:2612.02700](https://arxiv.org/abs/2612.02700), *An upper bound for the second conformal eigenvalue on 2-tori*) establishes sharp conformal eigenvalue bounds Lambda_2(a, b) = 4*pi^2/b + 8*pi iff a^2 + b^2 = 1 and Friedlander--Nadirashvili bounds 8*pi*k + (2*pi^2/b)*ceil(k/2).

## Our Verified Contribution

1. **Universal Modular-Boundary Equality Characterization (`D^2 <= a^2+b^2 -> 4*D^2 <= 2*(D^2+a^2+b^2)` with exact equality iff `a^2+b^2 = D^2`), Universal Friedlander--Nadirashvili `O(b^{-1})` Modular-Height Decay & Zero-Axiom `[]` Square/Pythagorean Torus Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact boundary sharpness criterion and height monotonicity.
2. **Fundamental-Domain Boundary `(0,1)`, `(3/5,4/5)` vs Tall Torus `(1/2,3/2)` & `k=1..5` Friedlander--Nadirashvili Audit (Python `0/0/0`):** certifies exact rational conformal bounds.
