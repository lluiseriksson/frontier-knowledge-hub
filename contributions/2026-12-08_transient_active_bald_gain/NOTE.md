# Label-efficient active learning for early transient classification (`arXiv:2612.11320`)

- **Cycle:** `#2183` | **Contrib:** `#18849` | **Sweep:** `#20635`
- **Opportunity ID:** `OPP-2026-12-08-20665`
- **Domain:** `Active Learning & Astronomical Transients (astro-ph.IM)`
- **Python Verifier (`-W error`):** [`verify_transient_active_bald_gain.py`](./verify_transient_active_bald_gain.py) — `CHECKS=2`, `OVERALL: ALL PASS`, `CERT_SHA256=7850e6c43d839936775604c75a3e8a7d833bddebbc5c57d3e1699a1cca625af6`
- **Lean 4.36.0 Module:** [`lean/TransientActiveBaldGain.lean`](./lean/TransientActiveBaldGain.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies batch Fisher information trace reduction under labeling, positive regularized Fisher denominator >= 1, and exact quadratic BALD Jensen identity.

- Verified 2 exact-Q diagonal Fisher batch acquisition traces and Tsallis BALD disagreement variance identities
- Formalized 20 Init-only Lean 4.36.0 theorems including fisherDen_ge_one, baldGap2_eq_jensen, and baldGap2_consensus (ALL_ZERO_BAD)
