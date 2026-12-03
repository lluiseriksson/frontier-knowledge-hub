# FLEX-E Embedded Linear Feasibility Solver: Constructive Lean 4 Dimension-Universal Farkas Certificate Soundness & Phase-I Singleton-Slack Equivalence

- **Original Paper:** Andrea Ghezzi, Jonathan Frey, Anton Pozharskiy, Gianluca Frison & Moritz Diehl, [arXiv:2612.02120](https://arxiv.org/abs/2612.02120)
- **Date (UTC):** 2026-12-03T02:44:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6238519da1b8d67a`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_farkas_flexe.py`](src/verify_farkas_flexe.py), [`lean/FarkasFlexE.lean`](lean/FarkasFlexE.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andrea Ghezzi, Jonathan Frey, Anton Pozharskiy, Gianluca Frison, and Moritz Diehl ([arXiv:2612.02120](https://arxiv.org/abs/2612.02120), *FLEX-E: a structure-exploiting linear feasibility solver for embedded optimization*) exploit Phase-I singleton slack columns for dense linear feasibility problems and report infeasibility exclusively with verified Farkas certificates.

## Our Verified Contribution

1. **Dimension-Universal Bilinear Transpose, Farkas Certificate Soundness & Singleton-Slack Equivalence (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively for EVERY `m × n` linear system `(A, b)`: (a) exact bilinear transpose identity `y^T (A x) = (A^T y)^T x`; (b) universal Farkas certificate soundness: whenever `y >= 0`, `A^T y = 0`, and `y^T b < 0`, NO `x` satisfies `A x <= b`; and (c) exact Phase-I singleton-slack equivalence `(A x <= b) <-> (∃ s >= 0, A x + s = b)`.
2. **298-Check Embedded LP Farkas & Singleton-Slack Audit (Python `0/0/0`):** Audits 234 Farkas bilinear/infeasibility probes across 4 embedded LP instances and 64 singleton-slack equivalence probes.
