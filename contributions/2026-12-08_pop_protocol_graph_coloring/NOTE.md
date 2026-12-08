# A Space and Time Optimal Population Protocol for O(Delta)-Colouring Graphs (`arXiv:2612.11611`)

- **Cycle:** `#1996` | **Contrib:** `#18507` | **Sweep:** `#20003`
- **Opportunity ID:** `OPP-2026-12-08-20033`
- **Domain:** `Distributed Algorithms & Population Protocols (cs.DC)`
- **Python Verifier (`-W error`):** [`verify_pop_protocol_graph_coloring.py`](./verify_pop_protocol_graph_coloring.py) — `CHECKS=91`, `OVERALL: ALL PASS`, `CERT_SHA256=5705267eb23f63f8f6506e43c5ed163ab132689a4d142a782b99bc78e27b873c`
- **Lean 4.36.0 Module:** [`lean/PopProtocolGraphColoring.lean`](./lean/PopProtocolGraphColoring.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Certifies geometric conflict-edge drift delta = (alpha-1)/(alpha m), Bernoulli inverse tail bounds (1-delta)^t <= (1+t delta)^{-1}, and K_3 conflict drop.

- Verified 91 exact-Q geometric drift bounds, telescoping finite-horizon expectations, and explicit transition potentials on K_3
- Formalized 20 Init-only Lean 4.36.0 theorems including shrinkNumer_nonneg, potentialDrop_additive, and palette_overflow_margin (ALL_ZERO_BAD)
