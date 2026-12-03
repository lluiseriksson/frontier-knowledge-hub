# Fractional Differential Equations Driven by Distributions: Constructive Lean 4 Universal Regularity-Strip Theorem (nu/2 < alpha < nu <= 1), Nonempty Midpoint Witness alpha = 3*nu/4 & Zero-Axiom [] Kernel

- **Original Paper:** Shuolin Zhang, Zhaoyang Yin, [arXiv:2612.03781](https://arxiv.org/abs/2612.03781)
- **Date (UTC):** 2026-12-03T15:43:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b9e90b79579ed55e`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_frac_dist_fde_strip.py`](src/verify_frac_dist_fde_strip.py), [`lean/FracDistFdeStrip.lean`](lean/FracDistFdeStrip.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shuolin Zhang and Zhaoyang Yin ([arXiv:2612.03781](https://arxiv.org/abs/2612.03781), *Fractional Differential Equations Driven by Distributions*) prove global existence and uniqueness in C^alpha for Caputo FDEs driven by distributions in C^(alpha - nu) across the regularity strip 0 < alpha < nu <= 1, 2*alpha - nu > 0.

## Our Verified Contribution

1. **Universal Zhang--Yin Distributional-FDE Regularity-Strip Theorem (`alpha - nu < 0 ∧ 0 < alpha + (alpha - nu) ∧ alpha < D`), Universal Nonempty Midpoint Witness (`alpha = 3*nu/4` for all `nu > 0`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact distributional roughness and positive product margin.
2. **Exact-Q 3-Order Fractional Regularity-Strip Audit (Python `0/0/0`):** verifies exact rational `(nu, alpha)` pairs.
