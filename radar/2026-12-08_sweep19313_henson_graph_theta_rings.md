# Sweep #19313 — Measures on Classes of Graphs I: Henson Graphs and Their Complements (`arXiv:2612.11673`, Cycle #1751)

- **Date:** 2026-12-08
- **Paper:** *Measures on Classes of Graphs I: Henson Graphs and Their Complements*, `arXiv:2612.11673` (`Model Theory, Combinatorics & Tensor Categories (math.LO, math.CO, math.RT)`)
- **Contribution:** [#17922 — `contributions/2026-12-08_henson_graph_theta_rings/NOTE.md`](../contributions/2026-12-08_henson_graph_theta_rings/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19343` | **Verifier SHA-256:** `cb67f8c3f5686ccb2b77f038bded625c675c2bd47889caa09fa6efe968b53deb`
- **Verification:** **CLEAN PASS** — `python -W error verify_henson_graph_theta_rings.py` -> `CHECKS=31`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HensonGraphThetaRings.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified false-twin core reduction, universal self-nilpotency a_F^2 = 0 for nonempty F, and exact neighborhood embedding separation K_4 ~_- Pri vs K_5 !~_- Pri
- Checked Boolean lattice Mobius inclusion-exclusion alternations governing conic and anticonic amalgamation expansions
- Formalized 20 Init-only Lean 4.36.0 theorems for triangular prism regularity, K3/K4/K5 edge separation, clique linking bounds, and Boolean inclusion-exclusion (ALL_ZERO_BAD)
