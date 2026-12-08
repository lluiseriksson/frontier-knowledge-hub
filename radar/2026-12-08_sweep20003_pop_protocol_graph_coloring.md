# Sweep #20003 — A Space and Time Optimal Population Protocol for O(Delta)-Colouring Graphs (`arXiv:2612.11611`, Cycle #1996)

- **Date:** 2026-12-08
- **Paper:** *A Space and Time Optimal Population Protocol for O(Delta)-Colouring Graphs*, `arXiv:2612.11611` (`Distributed Algorithms & Population Protocols (cs.DC)`)
- **Contribution:** [#18507 — `contributions/2026-12-08_pop_protocol_graph_coloring/NOTE.md`](../contributions/2026-12-08_pop_protocol_graph_coloring/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20033` | **Verifier SHA-256:** `5705267eb23f63f8f6506e43c5ed163ab132689a4d142a782b99bc78e27b873c`
- **Verification:** **CLEAN PASS** — `python -W error verify_pop_protocol_graph_coloring.py` -> `CHECKS=91`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PopProtocolGraphColoring.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 91 exact-Q geometric drift bounds, telescoping finite-horizon expectations, and explicit transition potentials on K_3
- Formalized 20 Init-only Lean 4.36.0 theorems including shrinkNumer_nonneg, potentialDrop_additive, and palette_overflow_margin (ALL_ZERO_BAD)
