# Sweep #20050 — LoopMax: Aggressive Speculative Decoding for Looped Transformers (`arXiv:2612.11533`, Cycle #2043)

- **Date:** 2026-12-08
- **Paper:** *LoopMax: Aggressive Speculative Decoding for Looped Transformers*, `arXiv:2612.11533` (`Speculative Decoding & Looped Transformers (cs.AI)`)
- **Contribution:** [#18554 — `contributions/2026-12-08_loopmax_speculative_acceptance/NOTE.md`](../contributions/2026-12-08_loopmax_speculative_acceptance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20080` | **Verifier SHA-256:** `d22784c3271a58c3fcb7fd7027c765d5b1193978a1202fd27d153caaaef32266`
- **Verification:** **CLEAN PASS** — `python -W error verify_loopmax_speculative_acceptance.py` -> `CHECKS=10`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LoopmaxSpeculativeAcceptance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 10 exact-Q speculative acceptance identities A = 1 - TV(s, q) and residual rejection-sampling recovery across token vocabularies
- Formalized 20 Init-only Lean 4.36.0 theorems including spec_identity_pointwise, minProbScaled_le_draft, and exact_match_residual_zero (ALL_ZERO_BAD)
