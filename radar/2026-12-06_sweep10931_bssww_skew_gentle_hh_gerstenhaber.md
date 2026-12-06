# Sweep #10931 — Gerstenhaber Algebra of Graded Skew-Gentle Algebras & Orbifold Surface Dictionary (`arXiv:2601.05325`, Cycle #934)

- **Date:** 2026-12-06
- **Paper:** *Hochschild cohomology of graded skew-gentle algebras: Gerstenhaber algebra structure and geometric interpretation*, `arXiv:2601.05325` (`Hochschild Cohomology, Gerstenhaber Algebras & Fukaya Categories`)
- **Contribution:** [#10382 — `contributions/2026-12-06_bssww_skew_gentle_hh_gerstenhaber/NOTE.md`](../contributions/2026-12-06_bssww_skew_gentle_hh_gerstenhaber/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10961` | **Lemma ID:** `LEM-2026-12-06-333316293`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_bssww_skew_gentle_hh_gerstenhaber.py`, `-W error`, 557 exact Gerstenhaber graded-Leibniz/Jacobi parity and gentle-vs-skew-gentle V_sp splitting checks, sha256 `ffc3a9405aa45ac299338a16aeedc250c4f26fd6a2cbe176273c750ac5c36bbd`) + Lean 4.36.0 (`BsswwSkewGentleHhGerstenhaber.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `ffc3a9405aa45ac299338a16aeedc250c4f26fd6a2cbe176273c750ac5c36bbd`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Algebraic Presentation & Gentle Comparison (Theorems Thm: basis-as-alg, Thm: relation of HH, gentle-vs-sg): gives complete generators, cup-product relations, Gerstenhaber brackets, and positive-degree V_sp^N split.
- Orbifold Surface Model (Theorem geom.cohom): reads HH*(A) generators and total winding-number degrees directly off partially wrapped orbifold surface stops.
