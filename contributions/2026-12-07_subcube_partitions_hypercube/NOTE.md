# Cycle #1348 — On Some Problems of Subcube Partitions

- **Source:** [arXiv:2612.06977](https://arxiv.org/abs/2612.06977) (`math.CO`)
- **Authors:** Manting Guo, Peiru Kuang, Yan Wang
- **Scope:** Exact exhaustive bitmask enumeration of subcube partitions of $\{0,1\}^d$ ($d=1,2,3$), Kraft volume law $\sum 2^{\dim C} = 2^d$, $f_{\{1,2\}}(d)$ edge-square partitions, $Q_3$ (`9`) & $Q_4$ (`272`) perfect matchings, irreducible counts $R_d$, and Corollary `cor:alphabet` maximizers $r \in \{1, 2\}$, plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact int/Fraction): [`verify_subcube_partitions_hypercube.py`](verify_subcube_partitions_hypercube.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`SubcubePartitionsHypercube.lean`](lean/SubcubePartitionsHypercube.lean)
