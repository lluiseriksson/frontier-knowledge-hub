# Sweep #9785 — Functorial Dold-Kan Correspondences via Morita Normalization (`arXiv:2610.28138`, Cycle #678)

- **Date:** 2026-12-05
- **Paper:** *Dold--Kan correspondences via Morita normalization*, `arXiv:2610.28138` (`Homological Algebra & Higher Category Theory / Simplicial & Cyclic Modules`)
- **Contribution:** [#9401 — `contributions/2026-12-05_dold_kan_morita_normalization/NOTE.md`](../contributions/2026-12-05_dold_kan_morita_normalization/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9815` | **Lemma ID:** `LEM-2026-12-05-333316037`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_dold_kan_morita_normalization.py`, `-W error`, 45 exact binomial/Mobius/cyclic/idempotent checks, sha256 `c6a1c979d6f091ff8aac981965ef2c06c5c5de72002c70990e980b1bd442aa4e`) + Lean 4.36.0 (`DoldKanMoritaNormalization.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `c6a1c979d6f091ff8aac981965ef2c06c5c5de72002c70990e980b1bd442aa4e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Functorial Morita normalization (`Theorem abstract-dk`): upgrades Lyubashenko and Getzler's Dold-Puppe idempotent projectors into a full equivalence `N : Ring_{k[Delta_max]} -> Ring_{N(k[Delta_max])}` yielding `Fun_k(C^{op}, A) ~ Fun_k(N(C)^{op}, A)`.
Non-degenerate hom-module rank formula (`Theorem rank-thm`): computes hom-module ranks of `N(Delta G)` explicitly from nondegenerate simplices of the automorphism simplicial set `G = Delta G(-, 0)`.
Self-duality classification (`Theorem dim-one-classification`): proves `(Delta G)^{op} ~ Delta G` (and normalization-compatible self-duality) holds precisely when `G` is 1-dimensional.
Cyclic family unification (`Section cyclic-family`): recovers Dwyer-Kan chain-complex models uniformly for duplicial, paracyclic, and `N`-cyclic modules.
