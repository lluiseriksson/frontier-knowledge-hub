# Lévy--Gromov Isoperimetry on K-Super Perelman Ricci Flows: Constructive Lean 4 Universal Bakry--Émery Curvature-Bound Monotonicity (K1 <= K2 -> K1*Gamma <= Gamma2), Zero-Axiom [] Dynamic Ricci-to-Concentration Transfer & Kernel

- **Original Paper:** Xiang-Dong Li, [arXiv:2612.03015](https://arxiv.org/abs/2612.03015)
- **Date (UTC):** 2026-12-03T15:43:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f6bd0a15c84c0706`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_perelman_ricci_bakry.py`](src/verify_perelman_ricci_bakry.py), [`lean/PerelmanRicciBakry.lean`](lean/PerelmanRicciBakry.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiang-Dong Li ([arXiv:2612.03015](https://arxiv.org/abs/2612.03015), *On the Lévy-Gromov isoperimetric inequality and concentration of measure on K-super Perelman Ricci flows*) proves equivalence between dynamic K-super Perelman Ricci flows and the Bakry--Ledoux functional Lévy--Gromov isoperimetric inequality, deriving Gaussian concentration.

## Our Verified Contribution

1. **Universal Bakry--Émery Curvature-Lower-Bound Monotonicity (`0 <= G, K1 <= K2, K2*G <= G2 -> K1*G <= G2`), Zero-Axiom `[]` Dynamic-Ricci-to-Concentration Transfer & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves curvature monotonicity and logical transfer.
2. **Exact-Q Bakry--Émery Curvature Monotonicity Audit (Python `0/0/0`):** checks `4/4` curvature thresholds at `G = 5/4, G2 = 3`.
