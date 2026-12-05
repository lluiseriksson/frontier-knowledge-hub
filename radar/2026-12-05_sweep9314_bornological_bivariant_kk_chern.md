# Sweep #9314 — Presentable Bivariant Bornological K-Theory, Nuclear Localisation & Diffeotopy Chern Isomorphism (`arXiv:2611.28329`, Cycle #661)

- **Date:** 2026-12-05
- **Paper:** *Bivariant K-theory for bornological algebras*, `arXiv:2611.28329` (`Algebraic K-Theory & Operator Algebras / Noncommutative Motives`)
- **Contribution:** [#8980 — `contributions/2026-12-05_bornological_bivariant_kk_chern/NOTE.md`](../contributions/2026-12-05_bornological_bivariant_kk_chern/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9344` | **Lemma ID:** `LEM-2026-12-05-333316020`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_bornological_bivariant_kk_chern.py`, `-W error`, 203 exact Schatten/gauge/Euler checks, sha256 `e113a531105dfa845a4dcf224f1e35f3498b950749c736eac9da769bdcf61d9e`) + Lean 4.36.0 (`BornologicalBivariantKkChern.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `e113a531105dfa845a4dcf224f1e35f3498b950749c736eac9da769bdcf61d9e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Presentable `KK^{born}` universal property (`thm:main:1`): Bousfield localizing `Ind(KK^{CMR})` restores countable coproducts for Meyer-Nest resolutions while preserving smooth homotopy invariance, excision, and operator-ideal stability.
Strongly nuclear monoidal localization (`thm:main2`): passing via `(-)^{rig}: BAlg <-> NBAlg` along all-`p` Schatten Banach colimits equips `KK^{nuc}` with a symmetric monoidal structure via right Bousfield localization.
Diffeotopy `K`-theory & UCT (`thm:main3`, `thm:main4`): `C` corepresents `K^{an}(K(-))` (`KK^{nuc}(C, C) ~ KU` for `K_S otimes L^p`, `p > 1`), proving a module Universal Coefficient Theorem on the `C`-localizing subcategory.
Local cyclic Chern isomorphism (`thm:main5`, `cor:smooth-chern`): complexifying maps `K_n^{an}(C_c^infty(M, K_S otimes L^p)) otimes C` isomorphically onto periodified compactly supported cohomology `bigplus_j H_c^{n+2j}(M, C)` and dually locally finite homology.
