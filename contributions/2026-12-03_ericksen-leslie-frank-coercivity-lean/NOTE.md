# Stochastic Ericksen--Leslie System with General Frank Constants: Constructive Lean 4 Universal Unequal-Frank Coercivity Equivalence, Universal Ginzburg--Landau Unit-Sphere Penalization & Zero-Axiom [] (3,2,5) Frank Kernel

- **Original Paper:** Zhewen Feng, Joseph F. Grotowski, Min-Chun Hong, Chris van der Heide, Jia Wu, [arXiv:2612.04344](https://arxiv.org/abs/2612.04344)
- **Date (UTC):** 2026-12-03T12:59:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9208afc3bed21198`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_ericksen_leslie_frank_coercivity.py`](src/verify_ericksen_leslie_frank_coercivity.py), [`lean/EricksenLeslieFrankCoercivity.lean`](lean/EricksenLeslieFrankCoercivity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhewen Feng, Joseph F. Grotowski, Min-Chun Hong, Chris van der Heide, and Jia Wu ([arXiv:2612.04344](https://arxiv.org/abs/2612.04344), *Existence of strong solutions of the stochastic Ericksen-Leslie system with general Frank constants*) prove existence of pathwise unique maximal strong solutions via Ginzburg--Landau approximation.

## Our Verified Contribution

1. **Universal Unequal-Frank Coercivity Comparison `kmin*(s+t+b) <= k1*s + k2*t + k3*b <= kmax*(s+t+b)`, Universal Ginzburg--Landau Penalization Nonnegativity & `S^2` Exact Vanishing & Zero-Axiom `[]` Unequal-Frank Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively uniform ellipticity equivalence and unit-director penalization.
2. **Unequal Frank Constants `(3/2, 1, 5/2)`, Pythagorean `S^2` Director `(2/3,2/3,1/3)` & `eps -> eps/2` 4x Penalization Audit (Python `0/0/0`):** certifies exact rational nematic energy bounds.
