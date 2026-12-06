# Sweep #10933 — Calabi-Yau Hilbert Polynomials from Polytope Boundaries via K-Theory Euler Inclusion-Exclusion & A-hat Formula (`arXiv:2601.02176`, Cycle #936)

- **Date:** 2026-12-06
- **Paper:** *Hilbert polynomials of Calabi Yau hypersurfaces in toric varieties and lattice points in polytope boundaries*, `arXiv:2601.02176` (`Toric Geometry, Calabi-Yau Hypersurfaces & Lattice Polytopes`)
- **Contribution:** [#10384 — `contributions/2026-12-06_weitsman_cy_hilbert_polytope_boundary/NOTE.md`](../contributions/2026-12-06_weitsman_cy_hilbert_polytope_boundary/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10963` | **Lemma ID:** `LEM-2026-12-06-333316295`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_weitsman_cy_hilbert_polytope_boundary.py`, `-W error`, 55 exact simplex boundary lattice point, K-theory inclusion-exclusion, CY Hilbert polynomial, and rational Ahat(x) checks, sha256 `d6acdb1aa68e10bd4cdd05656254bc14332920b10c6609fff26370e809cb960e`) + Lean 4.36.0 (`WeitsmanCyHilbertPolytopeBoundary.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `d6acdb1aa68e10bd4cdd05656254bc14332920b10c6609fff26370e809cb960e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- K-Theory Euler Inclusion-Exclusion (Theorem mainthm): matches 1 - prod L_i^* expansion in K(M) directly to combinatorial inclusion-exclusion across facets F_I.
- Geometric A-hat Polytope Boundary Formula (Theorem bdp, Corollary): proves the Ahat differential operator count and recovers 3k, 2k^2+2, and (5/6)k^3+(25/6)k.
