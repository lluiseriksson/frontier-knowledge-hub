# LoopMax: Aggressive Speculative Decoding for Looped Transformers (`arXiv:2612.11533`)

- **Cycle:** `#2043` | **Contrib:** `#18554` | **Sweep:** `#20050`
- **Opportunity ID:** `OPP-2026-12-08-20080`
- **Domain:** `Speculative Decoding & Looped Transformers (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_loopmax_speculative_acceptance.py`](./verify_loopmax_speculative_acceptance.py) — `CHECKS=10`, `OVERALL: ALL PASS`, `CERT_SHA256=d22784c3271a58c3fcb7fd7027c765d5b1193978a1202fd27d153caaaef32266`
- **Lean 4.36.0 Module:** [`lean/LoopmaxSpeculativeAcceptance.lean`](./lean/LoopmaxSpeculativeAcceptance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies unbiased speculative acceptance rate A = 1 - TV(s, q) via alpha(y) = min(1, s(y)/q(y)) and exact rejection-resampling target distribution recovery.

- Verified 10 exact-Q speculative acceptance identities A = 1 - TV(s, q) and residual rejection-sampling recovery across token vocabularies
- Formalized 20 Init-only Lean 4.36.0 theorems including spec_identity_pointwise, minProbScaled_le_draft, and exact_match_residual_zero (ALL_ZERO_BAD)
