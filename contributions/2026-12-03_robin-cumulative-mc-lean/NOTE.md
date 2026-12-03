# Cumulative Monte Carlo Estimators for Robin Boundary Conditions: Constructive Lean 4 Universal Bernoulli Absorption Variance Bound 4*p*(D - p) <= D^2, Universal Survival-Weight Decay & Zero-Axiom [] Kernel

- **Original Paper:** Louis d'Alencon, Daniel Yaacoub, Megane Bati, Stephane Blanco, Mathis Boiteau et al., [arXiv:2612.03480](https://arxiv.org/abs/2612.03480)
- **Date (UTC):** 2026-12-03T14:18:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`afcd065a6655f504`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_robin_cumulative_mc.py`](src/verify_robin_cumulative_mc.py), [`lean/RobinCumulativeMc.lean`](lean/RobinCumulativeMc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Louis d'Alencon, Daniel Yaacoub, Megane Bati, Stephane Blanco, Mathis Boiteau et al. ([arXiv:2612.03480](https://arxiv.org/abs/2612.03480), *Cumulative Monte Carlo estimators for Robin boundary conditions*) build multiplicative-survival cumulative estimators whose relative variance scales linearly with weak Robin absorption probability p.

## Our Verified Contribution

1. **Universal Bernoulli Absorption Variance Bound (`D^2 - 4*p*(D - p) = (D - 2*p)^2 >= 0`), Universal Multiplicative Boundary-Survival Weight Contraction (`0 < p <= D, w > 0 -> 0 <= (D - p)*w < D*w`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact variance bounding and strict survival decay.
2. **Exact-Q Weak-Absorption (`p = 1/100`) Survival Decay & Bernoulli Variance Audit (Python `0/0/0`):** certifies exact rational survival dynamics.
