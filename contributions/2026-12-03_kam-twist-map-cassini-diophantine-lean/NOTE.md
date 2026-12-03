# Invariant Lagrangian Tori in Nearly Integrable Hamiltonian Systems: Constructive Lean 4 Universal Cassini-Fibonacci Induction, Standard Twist-Map Symplectic det(DT) = 1 & Zero-Axiom [] Golden-Mean Diophantine Kernel

- **Original Paper:** Joachim Paulusch, [arXiv:2612.03314](https://arxiv.org/abs/2612.03314)
- **Date (UTC):** 2026-12-03T11:43:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cc7b577a5902191d`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_kam_twist_map_cassini_diophantine.py`](src/verify_kam_twist_map_cassini_diophantine.py), [`lean/KAMTwistMapCassiniDiophantine.lean`](lean/KAMTwistMapCassiniDiophantine.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Joachim Paulusch ([arXiv:2612.03314](https://arxiv.org/abs/2612.03314), *Invariant Lagrangian tori of class C^n in nearly integrable Hamiltonian systems with C^{2n} perturbations satisfying a Dini condition*) proves existence of `C^n` invariant KAM Lagrangian tori under Dini-regular perturbations.

## Our Verified Contribution

1. **Universal Cassini-Fibonacci Identity `F(n+1)*F(n-1) - F(n)^2 = (-1)^n` by Induction, Universal Standard Twist-Map Symplectic Jacobian `det(DT) = 1` & Zero-Axiom `[]` `n=5,10` Golden-Mean Convergent Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the unimodular Diophantine approximation backbone of golden-mean KAM tori.
2. **`n = 1..25` Cassini Identity, Golden-Mean Diophantine Constant `1/sqrt(5)` & Area-Preserving Twist-Map Jacobian Audit (Python `0/0/0`):** certifies exact determinant preservation across twist strengths.
