# Sweep #11946 — Trace Pairing and Groupoid Elliott Invariant for Non-Ample Etale Groupoids (`arXiv:2509.03759`, Cycle #1059)

- **Date:** 2026-12-06
- **Paper:** *A trace pairing and Elliott invariant for groupoid homology*, `arXiv:2509.03759` (`Operator Algebras, Topological Groupoids & Dynamical Systems`)
- **Contribution:** [#11215 — `contributions/2026-12-06_deeley_willett_groupoid_elliott/NOTE.md`](../contributions/2026-12-06_deeley_willett_groupoid_elliott/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11976` | **Lemma ID:** `LEM-2026-12-06-333316418`
- **Verification:** **CLEAN PASS** — 48 zero-float exact-Q/Z checks pass (SHA-256 `541f156c8a371109368fd30a1230a56e8c72877f95db23d1d2c11d50efbca8f4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- General Base Trace-Homology Pairing (Prop. intro pair): extends clopen measure pairings beyond ample groupoids to define the groupoid Elliott invariant (H_{**}(G), T(G), rho_H, [1]).
- Low-Dimensional & Orbit-Breaking HK-Goodness (Thms. 1 & 2): uses mapping-torus Chern characters and non-ample Putnam-Matui exact sequences to prove HK-goodness for Z-actions and orbit breaking in dim <= 3.
