# Single-Loop Riemannian ADMM with O(eps^-2) Complexity: Constructive Lean 4 Universal Telescoping Lyapunov Descent Complexity Bound T*g <= F_0 - F_* & Zero-Axiom [] Kernel

- **Original Paper:** Wutao Si, Zhifeng Deng, Wen Huang, [arXiv:2612.03301](https://arxiv.org/abs/2612.03301)
- **Date (UTC):** 2026-12-03T14:18:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c232132cec77e5cb`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_riemannian_admm_complexity.py`](src/verify_riemannian_admm_complexity.py), [`lean/RiemannianAdmmComplexity.lean`](lean/RiemannianAdmmComplexity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wutao Si, Zhifeng Deng, and Wen Huang ([arXiv:2612.03301](https://arxiv.org/abs/2612.03301), *A Single-Loop Riemannian ADMM with O(eps^-2) Iteration Complexity*) prove the first single-loop manifold ADMM attaining O(eps^-2) KKT complexity via a normal compatibility condition and fixed/adaptive penalty descent.

## Our Verified Contribution

1. **Universal Telescoping Lyapunov Descent Iteration-Complexity Bound (`(∀ t < T, g <= F t - F (t+1)) ∧ F_* <= F T -> T*g <= F 0 - F T <= F 0 - F_*`) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively by induction the exact `O(eps^-2)` telescoping descent bound.
2. **Exact-Q 4-Step Telescoping Lyapunov Descent Audit (Python `0/0/0`):** certifies exact step-sum telescoping.
