# Post-Lie Structures on the Complex Four-Dimensional Oscillator Lie Algebra (`arXiv:2612.08520`)

- **Cycle:** `#3286` | **Contrib:** `#25871` | **Sweep:** `#28857`
- **Opportunity ID:** `OPP-2026-12-10-28762`
- **Domain:** `Representation Theory / Rings and Algebras (math.RT; math.RA)`
- **Python Verifier (`-W error`):** [`verify_oscillator_post_lie_algebra.py`](./verify_oscillator_post_lie_algebra.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=71501abc6ea594c471b7b0aed7beb741222339d108fc50e9a00dc32c5fb1b0d1`
- **Lean 4.36.0 Module:** [`OscillatorPostLieAlgebra.lean`](./OscillatorPostLieAlgebra.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies full Jacobi identity across 4^3 basis triples of the complex 4D oscillator Lie algebra (eq:osc), 5-parameter derivation normal form D(alpha, beta, gamma, delta, eps) Leibniz rule across all basis pairs (lem:derivations, eq:der-normal-form), and post-Lie associator axioms (eq:induced Lie bracket).

- Verified 3 exact-Q Lie-algebraic suites confirming 64 basis Jacobi triples, 16x5-param derivation Leibniz verification, and post-Lie associator coherence
- Formalized 20 Init-only Lean 4.36.0 theorems including derivation_y_z_central_match, osc_bracket_antisym, and induced_bracket_zero_torsion (ALL_ZERO_BAD)
