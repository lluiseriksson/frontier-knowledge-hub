# Measures on Classes of Graphs I: Henson Graphs and Their Complements (`arXiv:2612.11673`)

- **Cycle:** `#1751` | **Contrib:** `#17922` | **Sweep:** `#19313`
- **Opportunity ID:** `OPP-2026-12-08-19343`
- **Domain:** `Model Theory, Combinatorics & Tensor Categories (math.LO, math.CO, math.RT)`
- **Python Verifier (`-W error`):** [`verify_henson_graph_theta_rings.py`](./verify_henson_graph_theta_rings.py) — `CHECKS=31`, `OVERALL: ALL PASS`, `CERT_SHA256=cb67f8c3f5686ccb2b77f038bded625c675c2bd47889caa09fa6efe968b53deb`
- **Lean 4.36.0 Module:** [`lean/HensonGraphThetaRings.lean`](./lean/HensonGraphThetaRings.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Computes exact theta rings Theta(G_n) of K_n-free Henson graphs modulo false-twin core linking, separating a_{K4} a_{Pri} = 0 (n>=6) from a_{K5} a_{Pri} != 0 (n>=7).

- Verified false-twin core reduction, universal self-nilpotency a_F^2 = 0 for nonempty F, and exact neighborhood embedding separation K_4 ~_- Pri vs K_5 !~_- Pri
- Checked Boolean lattice Mobius inclusion-exclusion alternations governing conic and anticonic amalgamation expansions
- Formalized 20 Init-only Lean 4.36.0 theorems for triangular prism regularity, K3/K4/K5 edge separation, clique linking bounds, and Boolean inclusion-exclusion (ALL_ZERO_BAD)
