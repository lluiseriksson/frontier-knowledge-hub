# Co-Designing Stochastic Systems with Closed-Loop MPC: Constructive Lean 4 Universal Quadratic Sizing Completing-the-Square Optimality, Universal Shadow-Price Lagrangian Weak Duality & Zero-Axiom [] MPC Co-Design Kernel

- **Original Paper:** Akhil S. Anand, Sebastien Gros, [arXiv:2612.04085](https://arxiv.org/abs/2612.04085)
- **Date (UTC):** 2026-12-03T12:59:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d6523d950053a610`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_mpc_codesign_shadow_price.py`](src/verify_mpc_codesign_shadow_price.py), [`lean/MpcCodesignShadowPrice.lean`](lean/MpcCodesignShadowPrice.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Akhil S. Anand and Sebastien Gros ([arXiv:2612.04085](https://arxiv.org/abs/2612.04085), *Co-Designing Stochastic Systems with Model Predictive Control in Closed Loop*) derive exact co-design gradients interpreted through closed-loop shadow prices of design-dependent MPC constraints.

## Our Verified Contribution

1. **Universal Quadratic Co-Design Sizing Optimality `A*J(d) - (A*C - B^2) = (A*d - B)^2 >= 0`, Universal Closed-Loop Shadow-Price Weak Duality & Complementary Slackness (`x <= u, lam >= 0 -> f + lam*(x - u) <= f`, equality at `x = u`) & Zero-Axiom `[]` Sizing Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively global sizing optimality and shadow-price duality.
2. **Quadratic Co-Design Optimum (`d* = 7/5, J* = 51/10`) & Interior-vs-Binding Shadow-Price Duality Audit (Python `0/0/0`):** certifies exact rational MPC co-design optimality.
