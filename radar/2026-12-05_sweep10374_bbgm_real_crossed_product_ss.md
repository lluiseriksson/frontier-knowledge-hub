# Sweep #10374 — Functoriality of Real & United Crossed Product K-Theory Spectral Sequences (`arXiv:2606.03123`, Cycle #822)

- **Date:** 2026-12-05
- **Paper:** *Functoriality of real crossed product K-theory spectral sequences with respect to group homomorphisms*, `arXiv:2606.03123` (`Real C*-Algebras, Crossed Products & United CRT-K-Theory Spectral Sequences`)
- **Contribution:** [#9912 — `contributions/2026-12-05_bbgm_real_crossed_product_ss/NOTE.md`](../contributions/2026-12-05_bbgm_real_crossed_product_ss/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10404` | **Lemma ID:** `LEM-2026-12-05-333316181`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_bbgm_real_crossed_product_ss.py`, `-W error`, 37 exact exterior-homology/CRT-periodicity/Bousfield checks, sha256 `841a000eff387eae848c0bb69a63247594aa55fe31103e473d99f83a52dacad5`) + Lean 4.36.0 (`BbgmRealCrossedProductSs.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `841a000eff387eae848c0bb69a63247594aa55fe31103e473d99f83a52dacad5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Reduced crossed-product descent (Proposition prop:amenable-kernel): proves amenable ker(Omega) forces Omega x id_A to factor continuously through G x_r A -> H x_r A for both real and complex C*-algebras.
- United CRT-spectral sequence naturality (Theorem intro main theorem): establishes CRT-module ABC spectral sequence functoriality generalizing Miller's complex theory to KO, KU, and KT jointly.
- Real higher-rank k-graph target: enables comparing real k-graph C*-algebras with underlying directed graph C*-algebras via Z^k crossed products.
