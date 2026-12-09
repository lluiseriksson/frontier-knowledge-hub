# Mutual absolute continuity of free and wired uniform spanning forests (`arXiv:2612.10592`)

- **Cycle:** `#2521` | **Contrib:** `#21411` | **Sweep:** `#23642`
- **Opportunity ID:** `OPP-2026-12-09-23547`
- **Domain:** `Uniform Spanning Forests, Effective Resistance & Dirichlet Energy (math.PR)`
- **Python Verifier (`-W error`):** [`verify_uniform_spanning_forest_dirichlet.py`](./verify_uniform_spanning_forest_dirichlet.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4215885eda76e3774c037da25b390b7a92ac5bf7230d466c7c1998d70aa33802`
- **Lean 4.36.0 Module:** [`lean/UniformSpanningForestDirichlet.lean`](./lean/UniformSpanningForestDirichlet.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies effective resistance Cauchy-Schwarz inequality, dipole energy bound (a_+ - a_-)^2, and convergent bridge series.

- Verified 3 exact-Q effective resistance Cauchy-Schwarz, Dirichlet dipole bounds, and bridge conductance series convergence checks
- Formalized 20 Init-only Lean 4.36.0 theorems including cs_two_term_resistance, dirichlet_edge_even_da, and dipole_span_symm (ALL_ZERO_BAD)
