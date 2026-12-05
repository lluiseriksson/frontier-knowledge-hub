# Sweep #8827 — Definably Isometric Cuboids Over Hensel Minimal Fields (`arXiv:2611.06413`, Cycle #599)

- **Date:** 2026-12-05
- **Paper:** *Definably isometric cuboids over Hensel minimal fields*, `arXiv:2611.06413` (`Model Theory of Valued Fields, 1-h-Minimality & Ultrametric Geometry`)
- **Contribution:** [#8520 — `contributions/2026-12-05_isometric_cuboids_hensel_minimal/NOTE.md`](../contributions/2026-12-05_isometric_cuboids_hensel_minimal/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8857` | **Lemma ID:** `LEM-2026-12-05-333315958`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 371 exact checks PASS (`REL_DIM_INVARIANCE_CHECKS`, `COUNTING_SEPARATION_CHECKS`, `LIPSCHITZ_SUPNORM_CHECKS`, `COSET_PROD_CHECKS`); Lean 4.36.0 `IsometricCuboidsHenselMinimal.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `b51a7f2e8d84c8ea95527a3599aafccbe1fdd32848caf3503fb9b39131467a63`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Definable Cuboid Isometry Rigidity (`Theorem theo:1.1`, `Lemma lemm:dim-type_intersection_with_ball`):** Over any non-trivially valued field whose theory is $1$-h-minimal, two cuboids in $K^n$ are definably isometric if and only if they coincide up to translation and coordinate permutation.
**1-Lipschitz Voxel Counting (`Proposition prop:counting_balls`):** Cells decompose into $N$ $1$-Lipschitz graphs whose voxelizations biject onto domains, bounding counts by $N\cdot m^{\dim(X)}$ to separate $n-i$ from $n-(i-1)$ at mismatch coordinates.
**Formal Verification:** Proved 20 zero-axiom Lean 4 theorems (pure decidable `match decide` without `Quot.sound`) plus 371 zero-float Python checks covering relative dimension types, nested intersection invariance, and voxel separation.
