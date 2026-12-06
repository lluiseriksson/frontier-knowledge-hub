# Sweep #11938 — Quarter-Plane Toeplitz Index Theory for Inversion-Symmetric Second-Order Topological Insulators (`arXiv:2509.09240`, Cycle #1051)

- **Date:** 2026-12-06
- **Paper:** *Index theory and bulk-boundary correspondence for inversion-symmetric second-order topological insulators*, `arXiv:2509.09240` (`Index Theory, Equivariant K-Theory & Topological Phases of Matter`)
- **Contribution:** [#11207 — `contributions/2026-12-06_hayashi_hoti_bulk_boundary_index/NOTE.md`](../contributions/2026-12-06_hayashi_hoti_bulk_boundary_index/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11968` | **Lemma ID:** `LEM-2026-12-06-333316410`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_hayashi_hoti_bulk_boundary_index.py`, `-W error`, 126 checks: R(Z/2) TRIM indicator parity mu_{3D} in {0,2} mod 4 & quarter-plane hinge/corner inversion sign cancellation) + Lean 4.36.0 (`HayashiHotiBulkBoundaryIndex.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `ee8a8a3fea429017e93802fd940a0ec56a8de608a296ccce28a31ae787d718db`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Even Indicator & Bulk-Hinge Index (Lem. symindeven & Thm. theorem3D): extends gapped symbols via trivial Wiener-Hopf partial indices to K^0_{Z/2}(tilde{T}^3) and proves hinge spectral flow parity.
- Chiral 2D Bulk-Corner Correspondence (Thm. theorem2D): descends via Thom isomorphism to K^1_{+-}(tilde{T}^2) to equate corner Fredholm index parity with half-indicator (1/2) mu_{2D}(H).
