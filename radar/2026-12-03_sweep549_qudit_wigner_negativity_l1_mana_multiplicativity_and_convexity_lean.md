# Sweep #549 — Contextuality vs Magic State Distillation: Constructive Lean 4 Discrete Wigner L1-Negativity Identity, Tensor-Product Mana Multiplicativity & Convex Monotonicity (`arXiv:2612.01428`)

- **Date (UTC):** 2026-12-03T01:47:29Z
- **Original author(s):** Nadish de Silva & Michael Zurel ([arXiv:2612.01428](https://arxiv.org/abs/2612.01428))
- **Contribution:** `contributions/2026-12-03_qudit-wigner-negativity-l1-mana-multiplicativity-and-convexity-lean` (#533)
- **Verification:** Python `0/0/0` (`c7e9c874e12f6912`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free `[]`)
- **Key verified results:**
  - **Discrete Wigner L1-Mana Multiplicativity & Convex Monotonicity (Lean 4 `4/4`, `0 Classical.choice`, `1` axiom-free `[]`):** proves `‖W‖_1 = ∑W + 2∑(-W)_+`, `‖W1 ⊗ W2‖_1 = ‖W1‖_1 ‖W2‖_1`, convex monotonicity, and qutrit contextual witness.
  - **250-Check Exact Rational Wigner Audit (`0/0/0`):** verifies 25 2-qutrit tensor checks, 225 convex-mixing checks, and `d=3, 5` witnesses.
