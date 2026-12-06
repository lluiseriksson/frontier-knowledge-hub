# Sweep #12410 — Higher Kazhdan Projections, Equivariant Euler Class, and Delocalised l^2-Betti Numbers (`arXiv:2507.20119`, Cycle #1078)

- **Date:** 2026-12-06
- **Paper:** *Euler characteristics, higher Kazhdan projections and delocalised l^2-Betti numbers*, `arXiv:2507.20119` (`Operator Algebras, Geometric Group Theory & L^2-Invariants`)
- **Contribution:** [#11614 — `contributions/2026-12-06_pooya_ren_wang_higher_kazhdan_euler/NOTE.md`](../contributions/2026-12-06_pooya_ren_wang_higher_kazhdan_euler/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12440` | **Lemma ID:** `LEM-2026-12-06-333316437`
- **Verification:** **CLEAN PASS** — 105 zero-float exact-Q/Z checks pass (SHA-256 `20c6e69450a800e6be9f4a86503940295e11a44056630efa7b72864b1a4d2338`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Baum-Connes Assembly of Euler Class (Thm. A): identifies the Emerson-Meyer combinatorial Euler class image with alternating stabilizer averaging projections and (-1)^n [p_n].
- Bass-Serre Formula & Non-Vanishing Delocalised Betti (Cors. B & C): proves -[p_1] = sum_v [rho_v] - sum_e [rho_e] and rational nonvanishing beta_{1,<g>}^{(2)}(G) in F_G.
