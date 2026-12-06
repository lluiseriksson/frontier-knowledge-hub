# Sweep #10937 — Framing-Free Associative K-Hall Algebra, Generalized K-Invariants & Non-Abelian Localization Wall-Crossing (`arXiv:2512.22360`, Cycle #940)

- **Date:** 2026-12-06
- **Paper:** *Generalized K-theoretic invariants and wall-crossing via non-abelian localization*, `arXiv:2512.22360` (`Enumerative Geometry, K-Hall Algebras & Wall-Crossing`)
- **Contribution:** [#10388 — `contributions/2026-12-06_karpov_moreira_k_hall_wall_crossing/NOTE.md`](../contributions/2026-12-06_karpov_moreira_k_hall_wall_crossing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10967` | **Lemma ID:** `LEM-2026-12-06-333316299`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_karpov_moreira_k_hall_wall_crossing.py`, `-W error`, 346 exact non-commutative rational K-Hall log/exp inversion and simple-wall commutator wall-crossing checks, sha256 `b8f47a8fbb2f3f99751b5cb0cd9d06dfb4d44691c02f127975c33117b7c4cceb`) + Lean 4.36.0 (`KarpovMoreiraKHallWallCrossing.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `b8f47a8fbb2f3f99751b5cb0cd9d06dfb4d44691c02f127975c33117b7c4cceb`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Associative K-Hall Algebra & Framing-Free Wall-Crossing (Theorems thm: associativity, thm: B): defines K-Hall multiplication and proves commutator wall-crossing including tilt stability.
- Joyce-Liu & Vertex Algebra Comparison (Theorems thm: comparisonJL, thm: liealgebrahom, thm: homliftsjoyce): constructs a Lie homomorphism sending Liu classes to epsilon classes.
