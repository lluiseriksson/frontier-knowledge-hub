# Sweep #23642 — Mutual absolute continuity of free and wired uniform spanning forests (`arXiv:2612.10592`, Cycle #2521)

- **Date:** 2026-12-09
- **Paper:** *Mutual absolute continuity of free and wired uniform spanning forests*, `arXiv:2612.10592` (`Uniform Spanning Forests, Effective Resistance & Dirichlet Energy (math.PR)`)
- **Contribution:** [#21411 — `contributions/2026-12-09_uniform_spanning_forest_dirichlet/NOTE.md`](../contributions/2026-12-09_uniform_spanning_forest_dirichlet/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23547` | **Verifier SHA-256:** `4215885eda76e3774c037da25b390b7a92ac5bf7230d466c7c1998d70aa33802`
- **Verification:** **CLEAN PASS** — `python -W error verify_uniform_spanning_forest_dirichlet.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true UniformSpanningForestDirichlet.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q effective resistance Cauchy-Schwarz, Dirichlet dipole bounds, and bridge conductance series convergence checks
- Formalized 20 Init-only Lean 4.36.0 theorems including cs_two_term_resistance, dirichlet_edge_even_da, and dipole_span_symm (ALL_ZERO_BAD)
