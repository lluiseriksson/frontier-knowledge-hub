# Sweep #20000 — A Proof of the Symmetric q-Stability Conjecture for Boolean Functions on [1/2,9] (`arXiv:2612.11578`, Cycle #1993)

- **Date:** 2026-12-08
- **Paper:** *A Proof of the Symmetric q-Stability Conjecture for Boolean Functions on [1/2,9]*, `arXiv:2612.11578` (`Information Theory & Discrete Boolean Analysis (cs.IT)`)
- **Contribution:** [#18504 — `contributions/2026-12-08_boolean_symmetric_q_stability/NOTE.md`](../contributions/2026-12-08_boolean_symmetric_q_stability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20030` | **Verifier SHA-256:** `2a8931a3232ee7d6c08aa5e0be958c1b3170b58cad03273a383f1c806bc1eeba`
- **Verification:** **CLEAN PASS** — `python -W error verify_boolean_symmetric_q_stability.py` -> `CHECKS=25`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BooleanSymmetricQStability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 25 exact-Q hypercube noise operators across n=3 balanced Boolean classes, complement symmetry, and exact q=9 dictator extremals
- Formalized 20 Init-only Lean 4.36.0 theorems including symSqKernel_flip_invariant, twoNoiseFlip_le_scale, and noise_transition_sum_unit (ALL_ZERO_BAD)
