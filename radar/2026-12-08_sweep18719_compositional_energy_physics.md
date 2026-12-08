# Sweep #18719 — Additive Pairwise Energy Composition, GD Contraction & Zero-Shot OOD Scaling (`arXiv:2612.09746`, Cycle #1602)

- **Date:** 2026-12-08
- **Paper:** *Generalizable Physics Simulation through Compositional Energy Minimization*, `arXiv:2612.09746` (`Physics-Informed Machine Learning, Energy-Based Models & Simulation (cs.LG)`)
- **Contribution:** [#17452 — `contributions/2026-12-08_compositional_energy_physics/NOTE.md`](../contributions/2026-12-08_compositional_energy_physics/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18749` | **Lemma ID:** `LEM-2026-12-08-333316961`
- **Verification:** **CLEAN PASS** — python -W error verify_compositional_energy_physics.py -> CHECKS=18/18, OVERALL: ALL PASS; lean -DwarningAsError=true CompositionalEnergyPhysics.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `0f49872f9c73c983e2686e6f7ae140595503b3b3416f863edcc6f7c163c2c71f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q verification of additive compositional equilibrium argmin sum E_theta(y, x_i, x_j) across zero-shot N=3 -> P=5 particle expansion and 3! permutations
Exact geometric 4^{-k} squared-error contraction verification for inner gradient-descent refinement steps over composed quadratic force potentials
Exact Table 1 rational comparisons confirming CPM dominates NPE & GNS across both in-distribution (0.1648 vs 0.3739/0.3971) and OOD Pos/Vel MSE (0.6245 vs 1.2163/0.9206)
