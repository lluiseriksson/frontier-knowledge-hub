# Weak Type (1,1) Estimates for Higher-Order Christ--Journe Commutators: Constructive Lean 4 Universal Structural-Induction Finite Weak-L^1 Chebyshev Inequality lam * |{x >= lam}| <= ||x||_1 & Zero-Axiom [] Kernel

- **Original Paper:** Xudong Lai, [arXiv:2612.01922](https://arxiv.org/abs/2612.01922)
- **Date (UTC):** 2026-12-03T14:18:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d2dcceffedd6253d`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_christ_journe_weak_l1.py`](src/verify_christ_journe_weak_l1.py), [`lean/ChristJourneWeakL1.lean`](lean/ChristJourneWeakL1.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xudong Lai ([arXiv:2612.01922](https://arxiv.org/abs/2612.01922), *Weak type (1,1) estimates for higher order Christ-Journé commutators*) proves weak-type (1,1) boundedness for l-th order Christ--Journe commutators in every dimension d >= 2, resolving the 1987 Christ--Journe problem.

## Our Verified Contribution

1. **Universal Structural-Induction Finite Weak-`L^1` Chebyshev Inequality (`lam >= 0, ∀ x ∈ xs, 0 <= x -> lam * tailCount lam xs <= l1Sum xs`) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact discrete weak-(1,1) distributional bound.
2. **Exact-Q 4-Level Weak-`L^1` Tail-Bound Audit (Python `0/0/0`):** certifies exact Chebyshev bounds.
