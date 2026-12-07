# Sweep #16238 — Finite Almost Groupoids, Isotropy Fibers & Coproducts (`arXiv:2612.06957`, Cycle #1346)

- **Date:** 2026-12-07
- **Paper:** *On finite almost groupoids*, `arXiv:2612.06957` (`math.GR`)
- **Contribution:** [#15191 — `contributions/2026-12-07_finite_almost_groupoids/NOTE.md`](../contributions/2026-12-07_finite_almost_groupoids/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16268` | **Lemma ID:** `LEM-2026-12-07-333316705`
- **Verification:** **CLEAN PASS** — 5/5 exhaustive finite almost groupoid, isotropy group, and coproduct congruence checks pass (SHA-256 `49236c16deb861d5b0e5cc5571350e16a0d5ed4b3fa3e9b25a22aec6a6cd1123`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exhaustively verified Propositions 1-3 across Cyclic_Z2_Z3_Z5 (order 10), LeftZero_Z3_x_3 (order 9), LeftZero_Z4_x_4 (order 16), and Coproduct_S3_Z4 (order 10).
- Verified theta(u)=u, u*u=u, iota(u)=u, theta(xy)=theta(x), theta(x^-1)=theta(x), associativity in isotropy fibers G(u), and normal subgroupoid closure of Is(G).
- Verified Proposition 4 finite coproduct isomorphism invariance G_1 |_| G_3 ~= G_2 |_| G_4.
