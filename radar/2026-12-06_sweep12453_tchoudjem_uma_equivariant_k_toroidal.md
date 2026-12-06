# Sweep #12453 — Tchoudjem-Uma (arXiv:2506.07867): Equivariant K-Theory of Cellular Toroidal Embeddings (`arXiv:2506.07867`, Cycle #1121)

- **Date:** 2026-12-06
- **Paper:** *Equivariant $K$-theory of cellular toroidal embeddings*, `arXiv:2506.07867` (`math.KT`)
- **Contribution:** [#11658 — `contributions/2026-12-06_tchoudjem_uma_equivariant_k_toroidal/NOTE.md`](../contributions/2026-12-06_tchoudjem_uma_equivariant_k_toroidal/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12483` | **Lemma ID:** `LEM-2026-12-06-333316480`
- **Verification:** **CLEAN PASS** — 15 zero-float GKM P^2, AB-localization & Weyl-invariant checks pass (SHA-256 `3662a2705ba9c4863cc981e098b6836a46125cf9cd4f82796702c65da9304c44`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact Laurent-polynomial GKM congruence modulo (1 - t^chi) on P^2 fixed points, ring closure, and the equivariant Koszul relation (L1-1)(L1-t1)(L1-t2) = 0.
Checked Atiyah-Bott holomorphic localization summing over fixed points to produce D * h_d(1, t1, t2) for d=0..3, plus W x W symmetric invariants and Steinberg ranks.
Formalized 20 constructive Lean 4.36.0 theorems proving GKM ring axioms, Koszul localization annihilation, Euler Pascal step identity, and double Weyl orders.
