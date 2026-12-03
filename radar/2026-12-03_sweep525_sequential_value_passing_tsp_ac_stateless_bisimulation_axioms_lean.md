# Sweep #525 — The Theory of Sequential Value Passing (TSP_ac): 100% Zero-Axiom Lean 4 Stateless Bisimilarity Equivalence & Soundness of Choice, Guard & NA Axioms (`arXiv:2612.01335`)

- **Date (UTC):** 2026-12-03T01:47:27Z
- **Original author(s):** Eduardo Costa Martins ([arXiv:2612.01335](https://arxiv.org/abs/2612.01335))
- **Contribution:** `contributions/2026-12-03_sequential-value-passing-tsp-ac-stateless-bisimulation-axioms-lean` (#509)
- **Verification:** Python `0/0/0` (`cd563a946dcbd260`), Lean 4.36.0 `3/3` (**3/3 ZERO AXIOMS `[]`**)
- **Key verified results:**
  - **100% Zero-Axiom (`3/3 []`) `TSP_ac` Stateless Bisimilarity & Axiom Soundness (Lean 4):** proves `BisimSL` equivalence laws and soundness of `A1, A2, A3, A6, G1–G4, NA1–NA4, NA6` over arbitrary `(D, Act)` with `[]` axioms.
  - **565-Check Operational Semantics Audit (`0/0/0`):** verifies all choice, guarded-command (`G1–G5`), and `NA` axioms plus separation certificates.
