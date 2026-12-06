# Sweep #11430 — Hochschild Cohomology Cup Products of Triangular Algebras Modeling T^2 and P^1 x P^1 (`arXiv:2511.18073`, Cycle #988)

- **Date:** 2026-12-06
- **Paper:** *Algebraic versions of T^2 and of P^1 x P^1 and Hochschild cohomology*, `arXiv:2511.18073` (`Hochschild Cohomology, Exceptional Collections & Noncommutative Algebra`)
- **Contribution:** [#10768 — `contributions/2026-12-06_dotsenko_solotar_torus_quadric_hochschild/NOTE.md`](../contributions/2026-12-06_dotsenko_solotar_torus_quadric_hochschild/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11460` | **Lemma ID:** `LEM-2026-12-06-333316347`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_dotsenko_solotar_torus_quadric_hochschild.py`, `-W error`, 16 checks) + Lean 4.36.0 (`DotsenkoSolotarTorusQuadricHochschild.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `7ecb1c57fecf3d87ae912a0e2481d58e991208eafc014228de1b34fc56afa1f0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Counterexamples to Generalized Bustamante Conjecture (Sections 2-3): realizes HH*(I(P)) ~ H*(T^2) and K_2 (x) K_2 with nontrivial cup products in triangular gl.dim=2 algebras.
- Deformation Cup-Product Collapse & Derived Divergence (Sections 4-5): demonstrates dimension-preserving cup-product loss and distinct deformation profiles under derived equivalence.
