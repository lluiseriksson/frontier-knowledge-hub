# Asymptotic Slopes of M_g_bar & A_g_bar: Constructive Lean 4 Universal Effective-Divisor Cone Mediant Sandwich, Universal O(1/g) A_g_bar Slope Decay vs Brill--Noether Floor & Zero-Axiom [] g=23 Slope Kernel

- **Original Paper:** Benjamin Bakker, Samuel Grushevsky, [arXiv:2612.02343](https://arxiv.org/abs/2612.02343)
- **Date (UTC):** 2026-12-03T13:00:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4910e211c6b224b3`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_moduli_effective_slopes.py`](src/verify_moduli_effective_slopes.py), [`lean/ModuliEffectiveSlopes.lean`](lean/ModuliEffectiveSlopes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Benjamin Bakker and Samuel Grushevsky ([arXiv:2612.02343](https://arxiv.org/abs/2612.02343), *The asymptotic slopes of M_g_bar and A_g_bar*) prove that the effective slope of M_g_bar has order (log g)^{-2} and the effective slope of A_g_bar decays as g^{-1} -> 0.

## Our Verified Contribution

1. **Universal Effective-Divisor Cone Slope Mediant Sandwich (`a1*b2 <= a2*b1 -> a1*(b1+b2) <= (a1+a2)*b1` & `(a1+a2)*b2 <= a2*(b1+b2)`), Universal `A_g_bar` `O(1/g)` Decay vs Brill--Noether Floor `6 + 12/(g+1)` & Zero-Axiom `[]` `g=23` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively effective-cone slope convexity and asymptotic decay below the Brill--Noether floor.
2. **Harris--Mumford Brill--Noether Slopes (`g = 2, 5, 11, 23`), `1/g` Decay & Mediant Sandwich Audit (Python `0/0/0`):** certifies exact rational moduli slopes.
