# A Proof of the Symmetric q-Stability Conjecture for Boolean Functions on [1/2,9] (`arXiv:2612.11578`)

- **Cycle:** `#1993` | **Contrib:** `#18504` | **Sweep:** `#20000`
- **Opportunity ID:** `OPP-2026-12-08-20030`
- **Domain:** `Information Theory & Discrete Boolean Analysis (cs.IT)`
- **Python Verifier (`-W error`):** [`verify_boolean_symmetric_q_stability.py`](./verify_boolean_symmetric_q_stability.py) — `CHECKS=25`, `OVERALL: ALL PASS`, `CERT_SHA256=2a8931a3232ee7d6c08aa5e0be958c1b3170b58cad03273a383f1c806bc1eeba`
- **Lean 4.36.0 Module:** [`lean/BooleanSymmetricQStability.lean`](./lean/BooleanSymmetricQStability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Certifies Bonami-Beckner Markov kernel row-sum conservation, balanced mean invariance E[T_rho g] = 1/2, and q=9 dictator extremality <= d^9 + (1-d)^9.

- Verified 25 exact-Q hypercube noise operators across n=3 balanced Boolean classes, complement symmetry, and exact q=9 dictator extremals
- Formalized 20 Init-only Lean 4.36.0 theorems including symSqKernel_flip_invariant, twoNoiseFlip_le_scale, and noise_transition_sum_unit (ALL_ZERO_BAD)
