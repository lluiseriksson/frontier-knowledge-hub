# Sweep #9831 — Keller Sequences, Localisation of K-Theory & Gillet-Waldhausen Resolution (`arXiv:2609.01473`, Cycle #724)

- **Date:** 2026-12-05
- **Paper:** *Keller sequences of exact infty-categories*, `arXiv:2609.01473` (`Higher Algebraic K-Theory & Exact Infinity-Categories`)
- **Contribution:** [#9447 — `contributions/2026-12-05_keller_sequences_exact_cats/NOTE.md`](../contributions/2026-12-05_keller_sequences_exact_cats/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9861` | **Lemma ID:** `LEM-2026-12-05-333316083`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_keller_sequences_exact_cats.py`, `-W error`, 148 exact heart-interval/op-duality/Waldhausen-S_k checks, sha256 `85b22bddfc97b787a0b2a402df6b005c1dbc8015f1a3a55e3b2dcdb613b4d9c1`) + Lean 4.36.0 (`KellerSequencesExactCats.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `85b22bddfc97b787a0b2a402df6b005c1dbc8015f1a3a55e3b2dcdb613b4d9c1`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Symmetric bifibre sequences in `Exact` (`Proposition prop:verdier`): shows `i: A -> C` is a Keller inclusion with cofibre `p` iff `p: C -> B` is a Keller projection with fibre `i`, invariant under `(-)^{op}` and sent to Verdier sequences by `st`.
- Localisation of algebraic `K`-theory (`Theorem thm:localisation`): proves `K(A) -> K(C) -> K(B)` is an exact sequence of spectra directly from geometric realisations `C_{in}^A -> B^~ <- C_{pr}^A`.
- Resolution & Gillet-Waldhausen (`Corollary cor:resolution`): yields `F(C) ~= F(st(C))` for any finitary Keller-localising additive invariant, showing `K` is initial on `Exact`.
