# Cycle #1358 — Connectivity and Graph Diameters of Univariate Tropical Classification Fans

- **Source:** [arXiv:2612.06868](https://arxiv.org/abs/2612.06868) (`math.CO` / `math.AG`)
- **Authors:** Zhenyu Xu, Tingbin Cao
- **Scope:** Exact activation-word enumeration verifying contiguous-block realizability (`lem:words`), run-word facet-adjacency graphs $H_L(q)$ for $(r, q) \in \{(2, 3), (3, 4)\}$ (exact star-transposition expansions $(r+1)!$ and double-path diameters), Cartesian product `eq:product` diameter additivity (`thm:facets`), and `thm:feasibility`, plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, pure integer): [`verify_tropical_classification_fan_diameters.py`](verify_tropical_classification_fan_diameters.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`TropicalClassificationFanDiameters.lean`](lean/TropicalClassificationFanDiameters.lean)
