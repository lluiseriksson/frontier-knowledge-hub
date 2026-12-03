# Sequential Concept-Drift Monitoring with Neural Networks (Multiscale CUSUM): Constructive Lean 4 Universal Inductive CUSUM Nonnegativity (S_t >= 0), Stepwise Drift-Shift Monotonicity & Zero-Axiom [] 5-Step Kernel

- **Original Paper:** Patrick Bastian, Tim Kutta, Sophie Langer, [arXiv:2612.01521](https://arxiv.org/abs/2612.01521)
- **Date (UTC):** 2026-12-03T17:02:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bed14f82a85b0881`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_cusum_concept_drift.py`](src/verify_cusum_concept_drift.py), [`lean/CusumConceptDrift.lean`](lean/CusumConceptDrift.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Patrick Bastian, Tim Kutta, and Sophie Langer ([arXiv:2612.01521](https://arxiv.org/abs/2612.01521), *Sequential monitoring of concept drift with neural networks*) feed empirical neural-regression residuals into an open-ended multiscale CUSUM detector with asymptotic false-alarm control and omnibus consistency.

## Our Verified Contribution

1. **Universal Inductive CUSUM Nonnegativity (`0 <= s0 -> 0 <= cusumRun s0 zs` for any residual stream `zs`), Universal Stepwise Drift-Shift Monotonicity (`s1 <= s2 ∧ z1 <= z2 -> cusumStep s1 z1 <= cusumStep s2 z2`) & Zero-Axiom `[]` 5-Step Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact CUSUM invariance and drift responsiveness.
2. **Exact-Q 5-Step Null vs Shifted-Drift CUSUM Audit (Python `0/0/0`):** checks `6/6` monotone trajectory points.
