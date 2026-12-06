# Sweep #10843 — Equivariant Coarse Groupoid G(X, Gamma) Model & Coarse Novikov Without Equivariant Embeddings (`arXiv:2604.25595`, Cycle #846)

- **Date:** 2026-12-06
- **Paper:** *A groupoid approach to the equivariant coarse Baum-Connes conjecture*, `arXiv:2604.25595` (`Equivariant Coarse Geometry, Etale Groupoids & Baum-Connes Conjecture`)
- **Contribution:** [#10294 — `contributions/2026-12-06_guo_groupoid_equivariant_coarse_bc/NOTE.md`](../contributions/2026-12-06_guo_groupoid_equivariant_coarse_bc/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10873` | **Lemma ID:** `LEM-2026-12-06-333316205`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_guo_groupoid_equivariant_coarse_bc.py`, `-W error`, 3028 exact finite-groupoid/orbit-quotient/negative-type-kernel checks, sha256 `7244e0e4f58ebb855bdec1320e20040f3b6986ff86d5577ede3d0ee3beaaba9a`) + Lean 4.36.0 (`GuoGroupoidEquivariantCoarseBc.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `7244e0e4f58ebb855bdec1320e20040f3b6986ff86d5577ede3d0ee3beaaba9a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Groupoid assembly equivalence (Theorem thm:intro_main): equates lim K_*^Gamma(P_d(X)) -> K_*(C^*(X)^Gamma) with groupoid Baum-Connes for G(X,Gamma).
- Equivariant a-T-menability criterion (Theorem cor:ECBC): G(X,Gamma) is a-T-menable iff X equivariantly coarsely embeds into Hilbert space.
- Weakened Novikov theorem (Theorem cor:ECNC): injectivity of mu_{X,Gamma} holds whenever X admits any coarse Hilbert embedding (without requiring equivariance).
