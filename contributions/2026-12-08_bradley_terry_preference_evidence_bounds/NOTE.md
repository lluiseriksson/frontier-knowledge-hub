# AI Safety: How Would We Know? Optimization, Evidence, and Assurance (`arXiv:2612.11547`)

- **Cycle:** `#2050` | **Contrib:** `#18561` | **Sweep:** `#20057`
- **Opportunity ID:** `OPP-2026-12-08-20087`
- **Domain:** `AI Safety Assurance & Bradley-Terry Models (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_bradley_terry_preference_evidence_bounds.py`](./verify_bradley_terry_preference_evidence_bounds.py) — `CHECKS=44`, `OVERALL: ALL PASS`, `CERT_SHA256=31fc92e298deb427e05d95b17b81fccce667fe936d832fa4fc257c959efc77dc`
- **Lean 4.36.0 Module:** [`lean/BradleyTerryPreferenceEvidenceBounds.lean`](./lean/BradleyTerryPreferenceEvidenceBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies multi-trial assurance failure amplification 1 - (1-p)^N monotonicity and Bradley-Terry pairwise preference duality P(x > z) + P(z > x) = 1.

- Verified 44 exact-Q assurance amplification bounds, Bradley-Terry tie symmetries, and stochastic transitivity guarantees
- Formalized 20 Init-only Lean 4.36.0 theorems including bt_winner_ge_half, failSurv_strict_lt_den, and amplification_monotone_step (ALL_ZERO_BAD)
