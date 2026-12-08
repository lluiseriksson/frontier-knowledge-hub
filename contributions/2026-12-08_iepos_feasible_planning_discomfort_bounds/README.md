# Cycle #2051 — Decentralized I-EPOS+ Feasibility Invariant & Clipped Path Discomfort (`arXiv:2612.11549`)

- **Paper:** Chuhao Qin, Srijoni Majumdar, Evangelos Pournaras, *Decentralized Planning-Coordination Refinement via Exploration of Temporary Constraint Violations*, [`arXiv:2612.11549`](https://arxiv.org/abs/2612.11549) (`cs.MA`, `cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_iepos_feasible_planning_discomfort_bounds.py`](./verify_iepos_feasible_planning_discomfort_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/IeposFeasiblePlanningDiscomfortBounds.lean`](./lean/IeposFeasiblePlanningDiscomfortBounds.lean)

## Verified Core Results
1. **Monotone Reference-Feasibility Invariant (`supplementary.tex`):** Exact multi-agent refinement trace verification that whenever the initial reference state satisfies zero constraint violation and reference updates require both zero violation and strict objective improvement, final returned coordinates maintain zero global violation while monotonically lowering combined objective $J_\beta = (1-\beta)\hat f_G + \beta\bar f_L$.
2. **Bounded Clipped Discomfort Metrics (`eq:compass_model`, `eq:supp-mapf-discomfort`, `eq:supp-fjsp-discomfort`):** Exact rational checks on $\min(1, D_n(v)/\kappa) \in [0, 1]$ and affine global–local trade-off weights $\beta \in [0, 1]$.
