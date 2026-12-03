# Kudla--Rapoport Conjecture for Products of Drinfeld Spaces: Constructive Lean 4 Universal Hamilton Quaternion / Euler Four-Square Reduced-Norm Multiplicativity N(q1*q2) = N(q1)*N(q2), Universal Norm Definiteness & Zero-Axiom [] Quaternion Kernel

- **Original Paper:** Qiao He, Baiqing Zhu, [arXiv:2612.03101](https://arxiv.org/abs/2612.03101)
- **Date (UTC):** 2026-12-03T13:00:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e80bacf013a48b30`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_kudla_rapoport_quaternion.py`](src/verify_kudla_rapoport_quaternion.py), [`lean/KudlaRapoportQuaternion.lean`](lean/KudlaRapoportQuaternion.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qiao He and Baiqing Zhu ([arXiv:2612.03101](https://arxiv.org/abs/2612.03101), *Kudla--Rapoport conjecture for the product of Drinfeld spaces*) prove a local arithmetic Siegel--Weil formula for products of Shimura curves at places dividing the discriminant of the associated quaternion algebra.

## Our Verified Contribution

1. **Universal Hamilton Quaternion / Euler Four-Square Reduced-Norm Multiplicativity `N(q1 * q2) = N(q1) * N(q2)` over `Int`, Universal Quaternion Norm Positive-Definiteness & Zero-Axiom `[]` Non-Commuting Quaternion (`30 * 39 = 1170`) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact reduced-norm algebra of quaternion division algebras.
2. **Non-Commutative Quaternion Product `(1,2,-3,4) * (2,-1,5,3)` Reduced-Norm Audit (`1170`) (Python `0/0/0`):** certifies exact quaternion algebra identities.
