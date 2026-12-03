# Forms Over Nonreal Function Fields: Constructive Lean 4 Universal 1-Fold Pfister Norm Multiplicativity, Nonreal Level-2 Isotropy Scaling & Zero-Axiom [] All-Primes p <= 29 Level <= 2 Kernel

- **Original Paper:** Dario Beraldo, [arXiv:2612.04301](https://arxiv.org/abs/2612.04301)
- **Date (UTC):** 2026-12-03T10:29:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8768ebebb2dc9299`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_pfister_forms_nonreal_fields.py`](src/verify_pfister_forms_nonreal_fields.py), [`lean/PfisterFormsNonrealFields.lean`](lean/PfisterFormsNonrealFields.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dario Beraldo ([arXiv:2612.04301](https://arxiv.org/abs/2612.04301), *Forms over nonreal function fields*) investigates quadratic forms, Pfister invariants, and isotropy over nonreal function fields.

## Our Verified Contribution

1. **Universal 1-Fold Pfister `<1, a>` Norm Multiplicativity, Universal Nonreal Level-2 Homogeneous Isotropy & Zero-Axiom `[]` `s(F_p) <= 2` (`p <= 29`) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively `(x^2 + a y^2)(u^2 + a v^2) = (xu - ayv)^2 + a(xv + yu)^2`, proves scaling closure of ternary isotropy, and exhaustively certifies `-1 = x^2 + y^2 (mod p)` solvability across all `10` primes `p <= 29` with zero axioms.
2. **1-Fold & 2-Fold Quaternion Pfister Multiplicativity, 25-Prime (`p <= 97`) Pfister Stufe `s(F_p) in {1, 2}` & Ternary Isotropy Audit (Python `0/0/0`):** verifies generalized Euler 4-square quaternion norm multiplicativity and `25/25` finite-field levels.
