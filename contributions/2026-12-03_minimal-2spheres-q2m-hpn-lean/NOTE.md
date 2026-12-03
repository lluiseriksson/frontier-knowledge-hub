# Minimal Two-Spheres in Complex Hyperquadrics Q_{2m} & HP^n: Constructive Lean 4 Universal Irreducible-Class Positivity Equivalence (1 <= k - 1 <-> k >= 2), Strict Dimension Monotonicity & Zero-Axiom [] Kernel

- **Original Paper:** Xiaoxiang Jiao, Zonghao Jie, [arXiv:2612.03726](https://arxiv.org/abs/2612.03726)
- **Date (UTC):** 2026-12-03T15:43:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cf5bf2020cfc91a6`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_minimal_2spheres_q2m_hpn.py`](src/verify_minimal_2spheres_q2m_hpn.py), [`lean/Minimal2spheresQ2mHpn.lean`](lean/Minimal2spheresQ2mHpn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaoxiang Jiao and Zonghao Jie ([arXiv:2612.03726](https://arxiv.org/abs/2612.03726), *Strongly Isotropic Minimal Two-Spheres of Constant Curvature in Complex Hyperquadrics and Quaternionic Projective Spaces*) classify all irreducible constant-curvature strongly isotropic minimal 2-spheres: exactly m - 1 classes in Q_{2m} (m >= 2) and n - 1 in HP^n (n >= 2), and none in lower dimensions.

## Our Verified Contribution

1. **Universal Jiao--Jie Irreducible-Class Positivity Equivalence (`1 <= classCount k <-> 2 <= k`), Strict Dimension Monotonicity (`2 <= k1 < k2 -> classCount k1 < classCount k2`) & Zero-Axiom `[]` `Q_4, HP^2, HP^5` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact threshold and strict monotonicity.
2. **Exact-Q `k = 2..14` Classification-Count Audit (Python `0/0/0`):** checks `13/13` positive counts and vanishing at `k = 1`.
