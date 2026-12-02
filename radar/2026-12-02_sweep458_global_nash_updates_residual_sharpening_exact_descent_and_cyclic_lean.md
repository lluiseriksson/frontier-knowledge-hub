# Sweep #458 — Global Nash Convergence Updates: Unconditional (d-N)/d Sharpening & Tightness of eq:residual-comparison + Zero-Axiom prop:exact-descent & lem:cyclic-return (`arXiv:2612.00811`)

- **Date (UTC):** 2026-12-02T21:49:28Z
- **Original author(s):** Qinyou Wang ([arXiv:2612.00811](https://arxiv.org/abs/2612.00811))
- **Contribution:** `contributions/2026-12-02_global-nash-updates-residual-sharpening-exact-descent-and-cyclic-lean` (#441)
- **Verification:** Python `0/0/0` (`e11cbe0fa4eac5eb`), Lean 4.36.0 `8/8` (`0 Classical.choice`, `5` axiom-free)
- **Key verified results:**
  - **Unconditional `(d-N)/d` Sharpening of `eq:residual-comparison` & `5` Zero-Axiom Theorems (Lean 4 `8/8`, `0 Classical.choice`, `5` axiom-free):** proves every player has a nonpositive deviation gain (`sum_a x_{ia} g_{ia} = 0`), forcing `V(x) <= D*J(x)^2 = (d-N)*J(x)^2` and `Phi(x) <= ((d-N)/d)*J(x)^2` (twice as tight on `2x2` games!), plus ZERO-AXIOM proofs of `prop:exact-descent`, `lem:cyclic-return`, and `2x2` tightness.
  - **804-Profile Exact Rational Bimatrix & `(N,m)` Tightness Audit (`0/0/0`):** audits Matching Pennies, Coordination, Battle of the Sexes, and `3x3` RPS, confirms exact attainment of `min Phi/J^2 = 1/4` and `max Phi/J^2 = 1/2 = D/d` on `2x2` games, `9` multi-player `(N,m)` families, and `prop:exact-descent`/`lem:cyclic-return` for `n = 1..15`.
