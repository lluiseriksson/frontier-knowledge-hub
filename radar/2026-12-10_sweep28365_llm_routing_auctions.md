# Sweep #28365 — Specialists Hold, Generalists Discount: Asymmetric Equilibrium in LLM Routing Auctions (`arXiv:2612.08681`, Cycle #3239)

- **Date:** 2026-12-10
- **Paper:** *Specialists Hold, Generalists Discount: Asymmetric Equilibrium in LLM Routing Auctions*, `arXiv:2612.08681` (`Computer Science and Game Theory / AI (cs.GT; cs.AI)`)
- **Contribution:** [#25494 — `contributions/2026-12-10_llm_routing_auctions/NOTE.md`](../contributions/2026-12-10_llm_routing_auctions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28270` | **Verifier SHA-256:** `d6c748871d1446bb81fad309307acdd0a5a631dbfd81abf5b00ae587e882d0fe`
- **Verification:** **CLEAN PASS** — `python -W error verify_llm_routing_auctions.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LlmRoutingAuctions.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q auction-theory suites confirming welfare-transfer invariance, positive single-crossing payoff step +1, and asymmetric equilibrium discount 3/10
- Formalized 20 Init-only Lean 4.36.0 theorems including welfare_transfer_cancellation, single_crossing_monotone_shift, and asymmetric_specialist_discount_pos (ALL_ZERO_BAD)
