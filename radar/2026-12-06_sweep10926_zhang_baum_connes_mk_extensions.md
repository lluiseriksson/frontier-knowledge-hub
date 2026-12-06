# Sweep #10926 — Baum-Connes, Strong Novikov & Mishchenko-Kasparov Assembly Permanence for Group Extensions (`arXiv:2601.09615`, Cycle #929)

- **Date:** 2026-12-06
- **Paper:** *The Baum-Connes and the Mishchenko-Kasparov assembly maps for group extensions*, `arXiv:2601.09615` (`Operator Algebras, Baum-Connes & Novikov Conjectures`)
- **Contribution:** [#10377 — `contributions/2026-12-06_zhang_baum_connes_mk_extensions/NOTE.md`](../contributions/2026-12-06_zhang_baum_connes_mk_extensions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10956` | **Lemma ID:** `LEM-2026-12-06-333316288`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_zhang_baum_connes_mk_extensions.py`, `-W error`, 102 exact group-extension pullback Lagrange index and isometric semidirect metric checks, sha256 `e38b2a7c7d628516ff4723e44b813e913e963b85eee549b6299dab8db63c6031`) + Lean 4.36.0 (`ZhangBaumConnesMkExtensions.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `e38b2a7c7d628516ff4723e44b813e913e963b85eee549b6299dab8db63c6031`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Extension Stability of Assembly Maps (Theorems first-main-thm-intro, second-main-thm-intro): transfers SNC, SAC, BCC, and rational Mishchenko-Kasparov injectivity RANC across exact sequences of discrete groups.
- Isometric Semidirect Products & Closure (Theorem third-main-thm-intro): establishes partial Milnor-Rips transfer for N x| G and closure under direct products, central extensions, and finite extensions.
