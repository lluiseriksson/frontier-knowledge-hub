# Sweep #28857 — Post-Lie Structures on the Complex Four-Dimensional Oscillator Lie Algebra (`arXiv:2612.08520`, Cycle #3286)

- **Date:** 2026-12-10
- **Paper:** *Post-Lie Structures on the Complex Four-Dimensional Oscillator Lie Algebra*, `arXiv:2612.08520` (`Representation Theory / Rings and Algebras (math.RT; math.RA)`)
- **Contribution:** [#25871 — `contributions/2026-12-10_oscillator_post_lie_algebra/NOTE.md`](../contributions/2026-12-10_oscillator_post_lie_algebra/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28762` | **Verifier SHA-256:** `71501abc6ea594c471b7b0aed7beb741222339d108fc50e9a00dc32c5fb1b0d1`
- **Verification:** **CLEAN PASS** — `python -W error verify_oscillator_post_lie_algebra.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OscillatorPostLieAlgebra.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Lie-algebraic suites confirming 64 basis Jacobi triples, 16x5-param derivation Leibniz verification, and post-Lie associator coherence
- Formalized 20 Init-only Lean 4.36.0 theorems including derivation_y_z_central_match, osc_bracket_antisym, and induced_bracket_zero_torsion (ALL_ZERO_BAD)
