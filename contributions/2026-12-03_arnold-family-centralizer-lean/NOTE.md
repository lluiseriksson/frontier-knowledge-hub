# Centralizer Dichotomy for the Arnold Circle-Diffeomorphism Family: Constructive Lean 4 Universal Integer-Iterate Centralizer Law f^[m] o f^[n] = f^[m+n] = f^[n] o f^[m], Universal Diffeomorphism Derivative Margin (2*pi*b < 1) & Zero-Axiom [] Arnold Kernel

- **Original Paper:** Wen Si, [arXiv:2612.03119](https://arxiv.org/abs/2612.03119)
- **Date (UTC):** 2026-12-03T14:18:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e73998c26ffd1060`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_arnold_family_centralizer.py`](src/verify_arnold_family_centralizer.py), [`lean/ArnoldFamilyCentralizer.lean`](lean/ArnoldFamilyCentralizer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wen Si ([arXiv:2612.03119](https://arxiv.org/abs/2612.03119), *A Centralizer Dichotomy for the Arnold Family*) classifies the global analytic centralizer of every Arnold circle diffeomorphism x -> x + a + b*sin(2*pi*x) (0 < b < 1/(2*pi)) as either the rotation group or precisely the integer iterates.

## Our Verified Contribution

1. **Universal Integer-Iterate Centralizer Law (`f^[m] (f^[n] x) = f^[m+n] x = f^[n] (f^[m] x)` on ANY Type `alpha` and ANY `f`), Universal Arnold Diffeomorphism Derivative Lower Margin (`0 <= k < D, -D <= c -> 0 < D*(D-k) <= D^2 + k*c`) & Zero-Axiom `[]` Arnold Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively universal iterate commutativity and strict orientation-preserving diffeomorphism margin.
2. **Arnold Derivative Margin (`>= 2/5 > 0`) & 275-Triple Discrete Circle Iterate-Centralizer Audit (Python `0/0/0`):** certifies exact rational diffeomorphism bounds.
