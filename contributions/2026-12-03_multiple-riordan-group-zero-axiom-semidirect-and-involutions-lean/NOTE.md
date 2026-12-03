# Multiple Riordan Group Involutions and Almost-Riordan Involutions: All-Zero-Axiom [] Lean 4 Semidirect Monoid Laws, Involution & Pseudo-Involution Iff

- **Original Paper:** Tian-Xiao He & Roksana Slowik, [arXiv:2612.03089](https://arxiv.org/abs/2612.03089)
- **Date (UTC):** 2026-12-03T03:40:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`343592dd0b6a5569`), Lean 4.36.0 `3/3` (**ALL 3 axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_multiple_riordan_involutions.py`](src/verify_multiple_riordan_involutions.py), [`lean/MultipleRiordanInvolutions.lean`](lean/MultipleRiordanInvolutions.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tian-Xiao He and Roksana Slowik ([arXiv:2612.03089](https://arxiv.org/abs/2612.03089), *Multiple Riordan group involutions and multiple almost-Riordan group involutions*) characterize involutions and pseudo-involutions in the multiple Riordan and almost-Riordan groups, generalizing classical Riordan-array `B`-sequence and alternating-sign involution criteria.

## Our Verified Contribution

1. **ALL-ZERO-AXIOM `[]` Abstract Riordan Semidirect Group Laws, Involution & Pseudo-Involution Characterizations (Lean 4 `3/3`, ALL 3 axiom-free `[]`, `0 Classical.choice`):** Proves constructively with **ZERO axioms (`[]`)** for ANY abstract contravariant `RiordanSystem G F`: (a) exact semidirect product associativity and two-sided identity for `(g1, f1) * (g2, f2) = (g1 * act(f1, g2), comp(f2, f1))`; (b) exact involution characterization `(g, f)^2 = (1, id) <-> (g * act(f, g) = 1 /\ comp(f, f) = id)`; and (c) exact pseudo-involution characterization `((g, f) * (1, negId))^2 = (1, id) <-> (g * act(comp negId f, g) = 1 /\ comp(comp negId f, comp negId f) = id)`.
2. **Exact Rational Riordan-Matrix Homomorphism & Involution/Pseudo-Involution Audit (Python `0/0/0`):** Verifies exact lower-triangular Riordan-matrix product isomorphism `(g1, f1)*(g2, f2)` over `Q`, `4` exact Riordan involutions, and `4` exact Riordan pseudo-involutions (including Pascal & Catalan families).
