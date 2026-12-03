# Higher-Order Nonlocal Gradient Phase Transitions: Constructive Lean 4 Universal Double-Well Two-Phase Zero Characterization (W(u) = 0 <-> u = +/-D), Euclidean Surface-Tension Sandwich Collapse & Zero-Axiom [] Kernel

- **Original Paper:** Andrea Braides, Marco Picerni, [arXiv:2612.03845](https://arxiv.org/abs/2612.03845)
- **Date (UTC):** 2026-12-03T15:43:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d5d3e542db5ed41f`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_nonlocal_phase_doublewell.py`](src/verify_nonlocal_phase_doublewell.py), [`lean/NonlocalPhaseDoublewell.lean`](lean/NonlocalPhaseDoublewell.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andrea Braides and Marco Picerni ([arXiv:2612.03845](https://arxiv.org/abs/2612.03845), *Higher-order nonlocal gradient theory of phase transitions: the higher-dimensional case*) compute the Gamma-limit of double-well functionals with higher-order Gagliardo seminorms and show that the anisotropic surface-tension sandwich collapses to an exact multiple of the 1D surface tension for Euclidean norms.

## Our Verified Contribution

1. **Universal Double-Well Nonnegativity & Pure-Phase Zero Characterization (`W(u,D) = (u^2 - D^2)^2 >= 0` and `W(u,D) = 0 <-> u = D ∨ u = -D`), Universal Euclidean Surface-Tension Sandwich Collapse & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructive phase-zero equivalence and sandwich collapse.
2. **Exact-Q 6-Point Double-Well & Euclidean Collapse Audit (Python `0/0/0`):** certifies exact zero locus `{-1, +1}` and tension collapse.
