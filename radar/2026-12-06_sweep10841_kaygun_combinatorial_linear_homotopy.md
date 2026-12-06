# Sweep #10841 — Uniform Quillen Equivalences & Differential Basis d_{i,n} Across Semisimplicial, Arboreal & Semicubical Models (`arXiv:2605.07573`, Cycle #844)

- **Date:** 2026-12-06
- **Paper:** *Combinatorial Models for Linear Homotopy Theories*, `arXiv:2605.07573` (`Combinatorial Models, Semisimplicial/Semicubical/Arboreal Dold-Kan & Differential Algebras`)
- **Contribution:** [#10292 — `contributions/2026-12-06_kaygun_combinatorial_linear_homotopy/NOTE.md`](../contributions/2026-12-06_kaygun_combinatorial_linear_homotopy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10871` | **Lemma ID:** `LEM-2026-12-06-333316203`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_kaygun_combinatorial_linear_homotopy.py`, `-W error`, 225 exact integer-matrix coface/differential-basis/cubical checks, sha256 `085b5da6cfca4b5944412c29f88295e39669aeb6dfce2ceaebf0450a9536fa6a`) + Lean 4.36.0 (`KaygunCombinatorialLinearHomotopy.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `085b5da6cfca4b5944412c29f88295e39669aeb6dfce2ceaebf0450a9536fa6a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Differential change of basis (Lemmas lem:ssimp-free-over-omega, lem:augmented-ssimp-free-over-omega-a): d_{i,n+1} d_{i,n} = 0 proves freeness over Omega and Omega_a.
- Quillen equivalences: establishes Quillen equivalences for semisimplicial, augmented semisimplicial, and arboreal height-one shadow models.
- Semicubical obstruction: proves the transferred semicubical sign-embedding Quillen adjunction is not a Quillen equivalence.
