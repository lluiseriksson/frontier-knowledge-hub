# Sweep #3966 — PerturbAlign: Adaptive Multi-Reference Learning for Cell Perturbation Response Prediction with LLMs: Constructive Lean 4 Universal multi-reference convex bound proving any non-negative weighted sum of two reference perturbation profiles bounded above by `u` (`r1 <= u`, `r2 <= u`) stays bounded by `(w1 + w2) * u` (`w1 * r1 + w2 * r2 <= (w1 + w2) * u`) (`arXiv:2612.01864`)

- **Date (UTC):** 2026-12-04T09:44:44Z
- **Original author(s):** Jie Deng, Dan Liu, Libo Zhang ([arXiv:2612.01864](https://arxiv.org/abs/2612.01864))
- **Contribution:** `contributions/2026-12-04_perturbalign-multiref-lean` (#3866)
- **Verification:** Python `0/0/0` (`cfd35fe5a6bec605`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal multi-reference convex bound proving any non-negative weighted sum of two reference perturbation profiles bounded above by `u` (`r1 <= u`, `r2 <= u`) stays bounded by `(w1 + w2) * u` (`w1 * r1 + w2 * r2 <= (w1 + w2) * u`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (PerturbAlign Multi-Reference Cell-Perturbation Convex Envelope) (`0/0/0`):** exact arithmetic audit (`cfd35fe5a6bec605`).
