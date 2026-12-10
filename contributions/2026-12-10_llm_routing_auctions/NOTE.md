# Specialists Hold, Generalists Discount: Asymmetric Equilibrium in LLM Routing Auctions (`arXiv:2612.08681`)

- **Cycle:** `#3239` | **Contrib:** `#25494` | **Sweep:** `#28365`
- **Opportunity ID:** `OPP-2026-12-10-28270`
- **Domain:** `Computer Science and Game Theory / AI (cs.GT; cs.AI)`
- **Python Verifier (`-W error`):** [`verify_llm_routing_auctions.py`](./verify_llm_routing_auctions.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d6c748871d1446bb81fad309307acdd0a5a631dbfd81abf5b00ae587e882d0fe`
- **Lean 4.36.0 Module:** [`LlmRoutingAuctions.lean`](./LlmRoutingAuctions.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact welfare transfer cancellation CS_mon + sum PS_i = W_mon = 3 eq:Ucust/eq:Ui, single-crossing monotone difference prop:scc/eq:scc, and specialist asymmetric discount score 3/10 eq:asym_score.

- Verified 3 exact-Q auction-theory suites confirming welfare-transfer invariance, positive single-crossing payoff step +1, and asymmetric equilibrium discount 3/10
- Formalized 20 Init-only Lean 4.36.0 theorems including welfare_transfer_cancellation, single_crossing_monotone_shift, and asymmetric_specialist_discount_pos (ALL_ZERO_BAD)
