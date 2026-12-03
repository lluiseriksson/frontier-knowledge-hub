# Sweep #493 — Blanchfield Pairings from the Burau Representation: Exact Squier Pairing Invariance, Braid Relation & Zero-Axiom Positive 3-Braid Alexander Cert in Lean 4 (`arXiv:2612.02280`)

- **Date (UTC):** 2026-12-03T00:04:30Z
- **Original author(s):** Koki Yanagida ([arXiv:2612.02280](https://arxiv.org/abs/2612.02280))
- **Contribution:** `contributions/2026-12-02_burau-blanchfield-squier-invariance-and-3braid-alexander-lean` (#476)
- **Verification:** Python `0/0/0` (`8a94cc4a66f22b88`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Exact 3-Strand Burau Braid Relation, Squier Invariance & Zero-Axiom 3-Braid Alexander Cert (Lean 4 `4/4`, `0 Classical.choice`, `1` axiom-free):** proves `B1 B2 B1 = B2 B1 B2`, `det(S) = 1+t+t^2`, `B_i(u)^T S(t) B_i(t) = S(t)` for all `t*u = 1`, and certifies `3_1, 8_{19}, 10_{124}` with `[]` axioms.
  - **Exact `Z[t, t^{-1}]` Derivative-Hermitian & 10-Knot Audit (`0/0/0`):** verifies skew-Hermiticity of `Omega(t)`, exact derivative identity for `Gamma_omega`, and exact palindromic Alexander polynomials for `10/10` positive 3-braid knots.
