# Sweep #11427 — The Atiyah-Segal-Singer G-Signature Formula for Witt G-Pseudomanifolds (`arXiv:2511.21586`, Cycle #985)

- **Date:** 2026-12-06
- **Paper:** *The G-signature theorem on Witt spaces*, `arXiv:2511.21586` (`Stratified Spaces, Equivariant K-Homology & Signature Index Theory`)
- **Contribution:** [#10765 — `contributions/2026-12-06_banagl_leichtnam_piazza_g_signature_witt/NOTE.md`](../contributions/2026-12-06_banagl_leichtnam_piazza_g_signature_witt/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11457` | **Lemma ID:** `LEM-2026-12-06-333316344`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_banagl_leichtnam_piazza_g_signature_witt.py`, `-W error`, 29 checks) + Lean 4.36.0 (`BanaglLeichtnamPiazzaGSignatureWitt.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `4d745eff57ac2fd931c7b99ca9e8421360cc1a8584ff13ab7a25e24f822bf7bb`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Witt G-Signature Localization Formula (Theorem 1.1): proves the equivariant intersection-cohomology signature formula via analytic KK-theory and wedge-metric signature classes.
- Strong Normal Non-Singularity via Transversality (Theorem 1.2): upgrades Goresky-MacPherson stratified homeomorphisms to G-equivariant stratified diffeomorphisms.
