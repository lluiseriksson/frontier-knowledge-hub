# Sweep #11416 — Abelian Decomposition of Magnetic Equivariant Graded Brauer Groups & K-Theory Twists (`arXiv:2512.03511`, Cycle #974)

- **Date:** 2026-12-06
- **Paper:** *Magnetic Equivariant Graded Brauer Group*, `arXiv:2512.03511` (`Equivariant K-Theory, Graded Brauer Groups & Magnetic Symmetries`)
- **Contribution:** [#10754 — `contributions/2026-12-06_serrano_uribe_magnetic_graded_brauer_group/NOTE.md`](../contributions/2026-12-06_serrano_uribe_magnetic_graded_brauer_group/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11446` | **Lemma ID:** `LEM-2026-12-06-333316333`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_serrano_uribe_magnetic_graded_brauer_group.py`, `-W error`, 4610 exact Clifford signature mod 8 Wall product, 8-element twisted extension & abelian cocycle checks, sha256 `1c4b8507c23522b82b6e0650bccd2099a36fd5e803dab2aa8d840d3fb09e052a`) + Lean 4.36.0 (`SerranoUribeMagneticGradedBrauerGroup.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `1c4b8507c23522b82b6e0650bccd2099a36fd5e803dab2aa8d840d3fb09e052a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Twisted Decomposition Theorem (Theorem decomposition GrBr): expresses magnetic graded central simple algebra classes explicitly using explicit 2-cocycles rho and beta.
- Non-Split Magnetic Extensions & K-Theory Twists (Sections 4-6): unifies Wall's Z/8 and Dyson's ten-fold classification and derives degree-shift and 4-periodicity in magnetic equivariant K-theory.
