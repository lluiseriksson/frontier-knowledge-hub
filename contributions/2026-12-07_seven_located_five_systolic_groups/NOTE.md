# Cycle #1396 — 7-Located 5-Systolic Groups Are Biautomatic

- **Source:** [arXiv:2612.07284](https://arxiv.org/abs/2612.07284) (`math.GR` / `math.GT`)
- **Author:** Koichi Oyakawa
- **Scope:** Exact integer combinatorial verification of 5-systolic complexes, $(k,\ell)$-dwheels (`def:dwheel`), and $7$-location (`def:m-location`): exact planar ($k+\ell-4$) vs non-planar ($k+\ell-3$) dwheel boundary length enumeration forcing $(k,\ell) \in \{(5,5), (5,6)\}$ with $(5,6)$ necessarily planar when $|\partial W| \le 7$, explicit finite $(5,5)$-dwheel and $(5,6)$-dwheel simplicial complexes satisfying local $5$-largeness and $7$-location, and exact discrete Gauss–Bonnet curvature $\sum_{v \in D^\circ}(6-\deg(v)) + \sum_{v \in \partial D}(4-\deg(v)) = 6$ and Euler formula $3F + |\partial D| = 2E$ on triangulated disk diagrams, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact integer/graph): [`verify_seven_located_five_systolic_groups.py`](verify_seven_located_five_systolic_groups.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`SevenLocatedFiveSystolicGroups.lean`](lean/SevenLocatedFiveSystolicGroups.lean)
