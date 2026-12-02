# Sweep #480 — Kernels of Mapping Class Group Representations (d <= g(g-1)): Exact Threshold Ordering, g=4 Coincidence & Symplectic Dehn-Twist Braid/Unipotence Proofs in Lean 4 (`arXiv:2612.01997`)

- **Date (UTC):** 2026-12-02T23:17:34Z
- **Original author(s):** Thiago Brevidelli ([arXiv:2612.01997](https://arxiv.org/abs/2612.01997))
- **Contribution:** `contributions/2026-12-02_mcg-representation-thresholds-symplectic-dehn-twists-and-sp2g-audit-lean` (#463)
- **Verification:** Python `0/0/0` (`c3a046f37d6d050e`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Exact Threshold Ordering (`4g-4 = g(g-1) <=> g=4`) & Symplectic Dehn-Twist Proofs (Lean 4 `4/4`, `0 Classical.choice`, `1` axiom-free):** proves `2g <= 3g-3 < 4g-4 <= g(g-1)` with exact gaps for all `g >= 4`, proves symplectic preservation, index-2 unipotence `(T - I)^2 = 0`, and braid relation `T_a T_b T_a = T_b T_a T_b`.
  - **Explicit `Sp(6, Z)` & `Sp(8, Z)` Humphries Generator Audit (`0/0/0`):** verifies thresholds for `g = 4..30` and explicitly checks `M^T J M = J`, `(M - I)^2 = 0`, and all `11` braid + `46` commutation relations across `g = 3, 4`.
