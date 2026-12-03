# Generalized PCA & 4th-Moment Consistency: Constructive Lean 4 Universal List-Induction Prefix-Eigenvalue PVE Bounds (0 <= sum(take k xs) <= sum xs) & Zero-Axiom [] 4th-vs-12th Moment & PVE(2) = 17/22 Kernel

- **Original Paper:** Jianwei Hu, Hongyuan Zhao, Ji Zhu, [arXiv:2612.01603](https://arxiv.org/abs/2612.01603)
- **Date (UTC):** 2026-12-03T15:43:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8aa3fced0629cc69`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gpca_consistency_pve.py`](src/verify_gpca_consistency_pve.py), [`lean/GpcaConsistencyPve.lean`](lean/GpcaConsistencyPve.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jianwei Hu, Hongyuan Zhao, and Ji Zhu ([arXiv:2612.01603](https://arxiv.org/abs/2612.01603), *Generalized PCA and its consistency*) introduce non-iterative closed-form GPCA and the degree of joint deviation generalizing PVE, proving high-dimensional consistency under a finite 4th-moment condition (relaxing 12th-moment assumptions).

## Our Verified Contribution

1. **Universal List-Induction Prefix-Eigenvalue PVE Bounds (`(∀ e ∈ xs, 0 <= e) -> 0 <= listSum (xs.take k) <= listSum xs` for all leading ranks `k : Nat`) & Zero-Axiom `[]` `(4 < 12, PVE(2) = 17/22)` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact `[0, 1]` variance-explained enclosure.
2. **Exact-Q Spiked-Spectrum PVE Monotonicity Audit (`0 <= PVE(0) <= ... <= PVE(6) = 1`, Python `0/0/0`):** checks `6/6` monotone rank steps.
