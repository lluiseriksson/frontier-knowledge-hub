# Sweep #18696 — Dependency-Depth Upper Bounds & Additive Space-Time Cut Profiles for Discrete Diffusion (`arXiv:2612.09773`, Cycle #1579)

- **Date:** 2026-12-08
- **Paper:** *Finite-Round Theory of Discrete Diffusion: Dependency Depth and Space-Time Information Bounds*, `arXiv:2612.09773` (`Diffusion Models, Distributed Information Theory & Finite-Round Complexity (cs.LG, cs.IT)`)
- **Contribution:** [#17429 — `contributions/2026-12-08_discrete_diffusion_spacetime_bounds/NOTE.md`](../contributions/2026-12-08_discrete_diffusion_spacetime_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18726` | **Lemma ID:** `LEM-2026-12-08-333316938`
- **Verification:** **CLEAN PASS** — python -W error verify_discrete_diffusion_spacetime_bounds.py -> CHECKS=610/610, OVERALL: ALL PASS; lean -DwarningAsError=true DiscreteDiffusionSpacetimeBounds.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `6ea6bd3f5f222a8595435361ab2fca577839fa52e00304d3278f3b76187db1b4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact verification of Theorem 2 additive space-time cut profile J <= (N - r_C)*B_C proving propagation delay r_C and bandwidth rounds m/B_C add rather than max
Exact layered-DAG coordinate-local CTMC table-entry complexity d*S^{k+1} and reverse-KL telescoping error ceiling checks across 610 rational instances
Exact tree-pipelining round optimality checks showing integer edge bit budget b >= 1 achieves matching Theta(R + m/B) scaling
