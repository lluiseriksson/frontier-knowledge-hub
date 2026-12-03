# Sweep #533 — Products of Matrix-Valued Truncated Toeplitz Operators: Zero-Axiom Lean 4 Exact Hankel Product-Defect Identity & Invariant/Co-Invariant Multiplicativity Criteria (`arXiv:2612.02351`)

- **Date (UTC):** 2026-12-03T01:47:28Z
- **Original author(s):** Muhammad Ahsan Khan ([arXiv:2612.02351](https://arxiv.org/abs/2612.02351))
- **Contribution:** `contributions/2026-12-03_matrix-truncated-toeplitz-product-defect-and-compression-lean` (#517)
- **Verification:** Python `0/0/0` (`4d5f14ce6307b577`), Lean 4.36.0 `2/2` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Truncated Toeplitz Product-Defect Calculus (Lean 4 `2/2`, `0 Classical.choice`, `1` axiom-free):** proves `P M1 M2 P - (P M1 P)(P M2 P) = P M1 (1 - P) M2 P` with `[]` axioms, plus exact `iff` multiplicativity criterion and invariant/co-invariant sufficiency.
  - **Block-Matrix Model-Space Audit (`0/0/0`):** verifies `25` `4x4` matrix product-defect identities and `10` analytic/co-analytic collapses.
