# Variational-Hemivariational Inequalities with Nonlinear History Dependence: Constructive Lean 4 Weak-Convexity Hypomonotonicity, m_A > rho Stability/Uniqueness & Clarke Sublinearity

- **Original Paper:** Pawel Szafraniec, [arXiv:2612.01753](https://arxiv.org/abs/2612.01753)
- **Date (UTC):** 2026-12-03T03:40:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2adc4a9bfd0a2e97`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_vhi_directional_sensitivity.py`](src/verify_vhi_directional_sensitivity.py), [`lean/VhiDirectionalSensitivity.lean`](lean/VhiDirectionalSensitivity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pawel Szafraniec ([arXiv:2612.01753](https://arxiv.org/abs/2612.01753), *Direct directional sensitivity for variational-hemivariational inequalities with nonlinear history dependence*) analyzes directional sensitivity of history-dependent variational-hemivariational inequalities with weakly convex, piecewise smooth scalar potentials and multivalued nonmonotone Clarke subgradients.

## Our Verified Contribution

1. **Weak-Convexity Hypomonotonicity, Coercive VHI Stability (`m_A > rho`) & Clarke Sublinearity (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) exact weak-convexity hypomonotonicity shift: shifting any monotone subdifferential by `-rho*x` satisfies `(xi_1 - xi_2)(x_1 - x_2) >= -rho (x_1 - x_2)^2`; (b) coercive VHI stability & uniqueness under `m_A > rho`: `(m_A - rho)(u_1 - u_2)^2 <= (f_1 - f_2)(u_1 - u_2)` and `f_1 = f_2 -> u_1 = u_2`; and (c) exact Clarke kink directional derivative `j'(0; d) = max(a*d, b*d)` positive homogeneity (`t >= 0`), subadditivity, and support-function domination `xi*d <= j'(0; d)` for all `xi in [a, b]`.
2. **1400-Check Clarke Hypomonotonicity & Exact VHI Sensitivity Audit (Python `0/0/0`):** Audits `1200` nonmonotone Clarke kink hypomonotonicity pairs, `150` closed-form VHI solutions verifying Lipschitz sensitivity `1/(m_A - rho)`, and `50` directional sublinearity checks.
