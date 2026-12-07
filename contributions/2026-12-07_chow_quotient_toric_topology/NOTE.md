# Cycle #1383 — Chow Quotient in Toric Topology

- **Source:** [arXiv:2612.07402](https://arxiv.org/abs/2612.07402) (`math.AG` / `math.AT`)
- **Authors:** Matvey A. Sergeev, Semyon O. Malygin
- **Scope:** Exact rational (`fractions.Fraction`) verification of Theorem `Kempf-Ness-Kirwan` moment-map weight rescaling, hypersimplices $\Delta(2,4), \Delta(2,5), \Delta(2,6), \Delta(3,6)$ (vertices $\binom{n}{k}$, centroids $k/n$), all $8$ GIT wall-crossing sign chambers of $\Delta(2,4)$, and general-position polystable moment-map barycenters (`momentmapcriterion`), plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_chow_quotient_toric_topology.py`](verify_chow_quotient_toric_topology.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`ChowQuotientToricTopology.lean`](lean/ChowQuotientToricTopology.lean)
