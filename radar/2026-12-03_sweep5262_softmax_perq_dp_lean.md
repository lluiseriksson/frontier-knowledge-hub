# Sweep #5262 — Model-Dependent Input Perturbation for Softmax Regression: Per-Query Differential Privacy and Random In-Context Learning: Constructive Lean 4 Universal Privacy-Odometer Budget Bound proving three sequential query spends `e1 + e2 + e3 <= eCap` enforce exact remaining budget `(eCap - (e1 + e2 + e3)) + e1 + e2 + e3 = eCap ∧ e1 + e2 <= eCap` (`arXiv:2612.05277`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Yilin Kang, Jian Li, Yong Liu, Jian Yang ([arXiv:2612.05277](https://arxiv.org/abs/2612.05277))
- **Contribution:** `contributions/2026-12-04_softmax-perq-dp-lean` (#5098)
- **Verification:** Python `0/0/0` (`690a37a45c03d87a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Privacy-Odometer Budget Bound proving three sequential query spends `e1 + e2 + e3 <= eCap` enforce exact remaining budget `(eCap - (e1 + e2 + e3)) + e1 + e2 + e3 = eCap ∧ e1 + e2 <= eCap` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Per-Query Differential Privacy Softmax-Regression Odometer Budget Bound) (`0/0/0`):** exact arithmetic audit (`690a37a45c03d87a`).
