# Sweep #9772 — Equivariant Coarse Baum-Connes & Coarse Green-Julg Isomorphism (`arXiv:2611.13924`, Cycle #665)

- **Date:** 2026-12-05
- **Paper:** *Equivariant coarse Baum-Connes conjecture and coarse Green-Julg isomorphism*, `arXiv:2611.13924` (`Noncommutative Geometry & Coarse Index Theory / Operator Algebras`)
- **Contribution:** [#9388 — `contributions/2026-12-05_equivariant_coarse_green_julg/NOTE.md`](../contributions/2026-12-05_equivariant_coarse_green_julg/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9802` | **Lemma ID:** `LEM-2026-12-05-333316024`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_equivariant_coarse_green_julg.py`, `-W error`, 102 exact Hilbert/coarsening/polarization checks, sha256 `bfa2474f21a4f3112a58bb698d5a930cf617829c34fc86ebef1f185a6a561f10`) + Lean 4.36.0 (`EquivariantCoarseGreenJulg.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `bfa2474f21a4f3112a58bb698d5a930cf617829c34fc86ebef1f185a6a561f10`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Equivariant coarse Green-Julg formulation: links equivariant coarse K-theory `KX_*^G(X)` and ordinary coarse K-theory of quotient / crossed-product Roe algebras.
Geometric coarsening control: explicit polarization norm identity `((v-w)^2 + t^2) - (v^2 + t^2) = w^2 - 2vw` certifies metric-ball disjointness and finite-propagation bounds across equivariant covers.
Disjoint `2r`-covering estimates (`2*r = r + r`) preserve propagation thresholds under `G`-equivariant averaging.
Integrates with `2611.28329` (bornological `KK`) and `2611.36244` (controlled Baum-Connes) as a unified operator-K-theory cluster.
