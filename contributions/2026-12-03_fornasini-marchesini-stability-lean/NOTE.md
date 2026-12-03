# Lyapunov Stability of 2D Fornasini--Marchesini Systems: Constructive Lean 4 Universal Wiener L^1 Contractivity Invariant (A + B <= D), Universal 2x2 Triangular Characteristic Polynomial Factorization & Zero-Axiom [] FM Kernel

- **Original Paper:** Alain Bourget, Tyler McMillen, [arXiv:2612.03115](https://arxiv.org/abs/2612.03115)
- **Date (UTC):** 2026-12-03T13:00:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f5eb5b41e047c9fb`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_fornasini_marchesini_stability.py`](src/verify_fornasini_marchesini_stability.py), [`lean/FornasiniMarchesiniStability.lean`](lean/FornasiniMarchesiniStability.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alain Bourget and Tyler McMillen ([arXiv:2612.03115](https://arxiv.org/abs/2612.03115), *Lyapunov Stability of Fornasini--Marchesini Systems: Wiener-Algebra Methods and a Complete 2x2 Classification*) classify Lyapunov stability of 2D Fornasini--Marchesini systems via Wiener-algebra transfer norms and det(I - zA - wB).

## Our Verified Contribution

1. **Universal 2D Fornasini--Marchesini Wiener `L^1` Contractivity Invariant (`A, B, M >= 0, A+B <= D, |x1|,|x2| <= M -> |A*x1 + B*x2| <= D*M`), Universal 2x2 Triangular Characteristic-Polynomial Factorization `det(I - zA - wB)` & Zero-Axiom `[]` FM Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively uniform 2D Lyapunov stability bounds.
2. **6x6 2D Fornasini--Marchesini Grid (`A=2/5, B=1/2`) Uniform Stability & 2x2 Characteristic-Polynomial Audit (Python `0/0/0`):** certifies exact rational 2D dynamics.
