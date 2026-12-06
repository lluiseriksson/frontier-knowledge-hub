# Sweep #11919 — Quasi-Flag Manifolds Realizing Weyl Quasi-Invariants via Moment Graphs (`arXiv:2509.23521`, Cycle #1032)

- **Date:** 2026-12-06
- **Paper:** *Quasi-flag manifolds and moment graphs*, `arXiv:2509.23521` (`Equivariant Algebraic Topology, Flag Manifolds & Cherednik Algebras`)
- **Contribution:** [#11188 — `contributions/2026-12-06_berest_liu_ramadoss_quasi_flag_manifolds/NOTE.md`](../contributions/2026-12-06_berest_liu_ramadoss_quasi_flag_manifolds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11949` | **Lemma ID:** `LEM-2026-12-06-333316391`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_berest_liu_ramadoss_quasi_flag_manifolds.py`, `-W error`, 36 checks: exact Z[x0,x1,x2] multivariate Q_k(S_2)/Q_1(S_3) divided-difference & multiplicity tests) + Lean 4.36.0 (`BerestLiuRamadossQuasiFlagManifolds.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `0b0f32e032224b557e3105237e2e353beb5897adc03fa86ee0e70552620ee69d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Topological Realization of Quasi-Invariants: constructs F_m(G, T) realizing Q_k(W) with Borel/GKM presentations and freeness over H^*(BT, Q).
- Nil-Hecke, DAHA & Generalized Borel Isomorphism: lifts nil-Hecke and rational Cherednik algebra actions topologically and proves H^*_G(F_m, Q)^W ~= H^*(BG, Q).
