# Sweep #10900 — Join-Tower Ganea Decompositions X_m(F,F') -> BG, Cohen-Macaulay Quasi-Invariants & E_com G_1 (`arXiv:2602.18682`, Cycle #903)

- **Date:** 2026-12-06
- **Paper:** *Ganea decompositions of classifying spaces*, `arXiv:2602.18682` (`Homotopy Decompositions of Classifying Spaces BG, Quasi-Invariants & Equivariant K-Theory`)
- **Contribution:** [#10351 — `contributions/2026-12-06_berest_liu_ramadoss_ganea_bg/NOTE.md`](../contributions/2026-12-06_berest_liu_ramadoss_ganea_bg/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10930` | **Lemma ID:** `LEM-2026-12-06-333316262`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_berest_liu_ramadoss_ganea_bg.py`, `-W error`, 71 exact flag Poincare polynomial, odd-sphere, and A1/A2 quasi-invariant modulo checks, sha256 `08515a57c813eb7761e71d19700c537ad62e8f11b5421dcd36fecca5bb7f6b0b`) + Lean 4.36.0 (`BerestLiuRamadossGaneaBg.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `08515a57c813eb7761e71d19700c537ad62e8f11b5421dcd36fecca5bb7f6b0b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Sharp join-tower homotopy decompositions (Theorem ThmI): realizes generalized quasi-invariant filtrations topologically as H^*(EG x_G (F * F'^{*m}), Q) for G/T and E_com G_1 with degenerating Bousfield-Kan spectral sequence.
- Explicit characteristic presentations & equivariant K-theory (Sections 3-6, Appendix): classifies transitive odd-sphere pairs, computes K_T^*(F_m) for flag manifolds, and proves an infinity-categorical Ganea theorem.
