# Sweep #10915 — Trivial Module Gorenstein Global Dimension, Morita-Takeuchi Invariance & GProj Monoidal Model Structures (`arXiv:2601.20249`, Cycle #918)

- **Date:** 2026-12-06
- **Paper:** *Gorenstein homological invariants and monoidal model categories of Hopf algebras*, `arXiv:2601.20249` (`Hopf Algebras, Gorenstein Homological Dimensions & Monoidal Model Categories`)
- **Contribution:** [#10366 — `contributions/2026-12-06_ren_zhu_hopf_gorenstein_monoidal/NOTE.md`](../contributions/2026-12-06_ren_zhu_hopf_gorenstein_monoidal/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10945` | **Lemma ID:** `LEM-2026-12-06-333316277`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_ren_zhu_hopf_gorenstein_monoidal.py`, `-W error`, 48 exact Frobenius norm-embedding and AS-Gorenstein polynomial-exterior dimension checks, sha256 `52758e2e6545aaba5c274f251b633f1a36189a96adcb285c4fe4b416a1c0eb4d`) + Lean 4.36.0 (`RenZhuHopfGorensteinMonoidal.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `52758e2e6545aaba5c274f251b633f1a36189a96adcb285c4fe4b416a1c0eb4d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Trivial-module Ggldim test & finite-dim criterion (Theorem thm-1): equates l.Ggldim, r.Ggldim, and Gpd(k), proving finite-dimensionality <=> artinian <=> Gpd(k)=0.
- Morita-Takeuchi invariance & monoidal model structures (Theorems thm-2, prop-3, thm-4): proves invariance of Ggldim and AS-Gorensteinness across biGalois extensions B and equips H-Mod and B-Mod_B^H with GProj monoidal model structures.
