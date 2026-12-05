# Sweep #10322 — Weak/Strong Topological Phase Dichotomy via Symmetry-Breaking Roe Algebras (`arXiv:2607.28181`, Cycle #770)

- **Date:** 2026-12-05
- **Paper:** *Consistent symmetry breaking and topological phases*, `arXiv:2607.28181` (`Coarse Geometry, Operator Algebras & Equivariant K-Theory`)
- **Contribution:** [#9860 — `contributions/2026-12-05_consistent_symmetry_breaking_roe/NOTE.md`](../contributions/2026-12-05_consistent_symmetry_breaking_roe/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10352` | **Lemma ID:** `LEM-2026-12-05-333316129`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_consistent_symmetry_breaking_roe.py`, `-W error`, 5268 exact Z^d-Brillouin/2-cocycle/Heisenberg checks, sha256 `ba33db74574b29bf676afa4c662efa7ae60114ef0d00eeed10d15d1b50cec5d8`) + Lean 4.36.0 (`ConsistentSymmetryBreakingRoe.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `ba33db74574b29bf676afa4c662efa7ae60114ef0d00eeed10d15d1b50cec5d8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Symmetry breaking Roe colimit: functorial inclusions C*(X)^G -> C*(X)^H assemble into C*(X)^S characterizing weak vs strong phases.
- Magnetic and real generalizations: extends weak/strong splitting identically to 2-cocycle projective symmetries and KO/KR K-theory.
- Non-abelian crystallographic boundary: shows sK_* ~= coarse K_* for Z^d and Heisenberg lattices, while failing surjectivity for general crystallographic Gamma at finite index.
