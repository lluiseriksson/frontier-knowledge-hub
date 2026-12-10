# SLIM: Synthesizing Bespoke Streaming Jobs under Guarded Invariants (`arXiv:2612.09179`)

- **Cycle:** `#3051` | **Contrib:** `#24566` | **Sweep:** `#27287`
- **Opportunity ID:** `OPP-2026-12-10-27192`
- **Domain:** `Databases & Distributed Systems (cs.DB; cs.DC)`
- **Python Verifier (`-W error`):** [`verify_slim_streaming.py`](./verify_slim_streaming.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c9e513be33075ce813c595cc61f7b89b2e5457c81562d3988c79e017ee2faa1a`
- **Lean 4.36.0 Module:** [`SLIMStreamingInvariants.lean`](./SLIMStreamingInvariants.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies watermark late-event admission safety ev + late < k_end + delta thm:stop, steady-state Little's Law live-memory bound sum lam*(ell+h)*(H+b) prop:live, and prefix-free Kraft checkpoint entropy inequality thm:entropy.

- Verified 3 exact-Q streaming systems suites covering watermark closing-time safety, Little's Law live state bounds, and Kraft entropy checkpoints
- Formalized 20 Init-only Lean 4.36.0 theorems including watermark_late_admission_safe, live_state_little_monotone, and eviction_after_closing_safe (ALL_ZERO_BAD)
