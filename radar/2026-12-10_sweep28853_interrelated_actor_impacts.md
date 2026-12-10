# Sweep #28853 — Conceptualising a framework to analyse impacts influenced by interrelated social actors (`arXiv:2612.08533`, Cycle #3282)

- **Date:** 2026-12-10
- **Paper:** *Conceptualising a framework to analyse impacts influenced by interrelated social actors*, `arXiv:2612.08533` (`Social Networks / Computers & Society / Multiagent (cs.SI; cs.CY; cs.MA)`)
- **Contribution:** [#25867 — `contributions/2026-12-10_interrelated_actor_impacts/NOTE.md`](../contributions/2026-12-10_interrelated_actor_impacts/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28758` | **Verifier SHA-256:** `e06e16aaa8bcc0070a0a1ae454a8470b5e996784dafef831b52713fbd4208009`
- **Verification:** **CLEAN PASS** — `python -W error verify_interrelated_actor_impacts.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true InterrelatedActorImpacts.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q multiagent social-impact suites confirming bilateral share conservation, temporal propagation reweighting 3/4, and robust MAD/Median dispersion 2/5
- Formalized 20 Init-only Lean 4.36.0 theorems including share_simplex_conservation, threshold_convex_balance, and impact_product_nonneg (ALL_ZERO_BAD)
