# Sweep #491 — Quiver Defining Relations & Derived Arrow Counts: Constructive Spanning-Forest Full-Rank Proof, Derived Difference in Lean 4 & Exact Q-RREF Matrix Audit (`arXiv:2612.01520`)

- **Date (UTC):** 2026-12-03T00:04:30Z
- **Original author(s):** Bohan Xing ([arXiv:2612.01520](https://arxiv.org/abs/2612.01520))
- **Contribution:** `contributions/2026-12-02_quiver-defining-relations-derived-arrow-counts-and-forest-rank-lean` (#474)
- **Verification:** Python `0/0/0` (`32487c54febc1a3b`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Constructive Forest Leaf-Peeling Full-Rank & Derived Arrow-Count Proofs (Lean 4 `5/5`, `0 Classical.choice`, `1` axiom-free):** proves `eq:derived-difference`, `cor:derived-arrow-count`, constructive full row rank for arrow-disjoint spanning forests, skew-gentle monomiality iff, and a zero-axiom `eg:three-arms` cert.
  - **Exact `Fraction` RREF & `Delta_C` Rank Audit (`0/0/0`):** verifies `eg:three-arms`, `12/12` arrow-disjoint equalities, `6/6` overlapping strict inequalities, and `16/16` skew-gentle `|S|+|E|` checks.
