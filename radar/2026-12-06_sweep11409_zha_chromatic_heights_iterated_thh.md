# Sweep #11409 — Chromatic Redshift of Iterated THH Homotopy Fixed Points of Connective Spectra (`arXiv:2611.23819`, Cycle #967)

- **Date:** 2026-12-06
- **Paper:** *Chromatic heights of homotopy fixed points of iterated topological Hochschild homology of connective spectra*, `arXiv:2611.23819` (`Chromatic Homotopy Theory & Topological Cyclic Homology`)
- **Contribution:** [#10747 — `contributions/2026-12-06_zha_chromatic_heights_iterated_thh/NOTE.md`](../contributions/2026-12-06_zha_chromatic_heights_iterated_thh/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11439` | **Lemma ID:** `LEM-2026-12-06-333316326`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_zha_chromatic_heights_iterated_thh.py`, `-W error`, 264 exact chromatic height redshift, Theorem 1.2 trichotomy & BP<n> support checks, sha256 `8bebbf0bb228f86c0d4989ba7f45bd4999445c5ab938e2412daec4187bb97e80`) + Lean 4.36.0 (`ZhaChromaticHeightsIteratedThh.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `8bebbf0bb228f86c0d4989ba7f45bd4999445c5ab938e2412daec4187bb97e80`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Redshift for Connective Iterated THH^{hT^n} (Theorem 1.1): shows homotopy fixed points of n-fold iterated THH raise chromatic height by n whenever m = -1 or m >= 1.
- Height-Zero Trichotomy & BP<n> Supports (Theorems 1.2 & 1.3): classifies all three height-0 behaviors and determines exact chromatic support {0,...,m+n} for m=2,3 on BP<n>.
