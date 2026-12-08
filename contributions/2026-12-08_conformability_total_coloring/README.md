# Proof of the Conformability Conjecture (`arXiv:2612.08238`)

**Paper:** *A proof of the Conformability Conjecture* (Guantao Chen, Frederic Folz, Songling Shan, arXiv:2612.08238).

## Verified Mathematical Content

1. **Conformability, Deficiency Parity & Padding (`lem:parity`, `lem:pairs`, `lem:conformability`):** Constructive swap-coloring algorithm for $n \le 2k, \Delta(G) \le k-1$ producing exact $(n-k)^+$ pairs and $2k-n$ singletons, alongside deficiency parity $p \equiv \operatorname{def}_\Delta(H) \pmod 2$.
2. **Type-2 Obstructions (`thm:main`, `cor:total`):** Exhaustive total coloring checks on $C_4$ ($\chi'' = 4 = \Delta + 2$), $K_{2,2}$, and $K_{3,3}$, confirming sharpness at $\Delta = n/2$.
3. **Dense-Graph 3-Walk Lower Bounds (`lem:walks`):** Exact adjacency matrix $A^3$ verification of $w_3(u,v) \ge \delta(2\delta - n)$ and deletion loss $((l-1)|U| + l\Delta(D))n^{l-2}$.

## Verification Artifacts

- `verify_conformability_total_coloring.py` — Pure-stdlib exact verifier (`python -W error`).
- `lean/ConformabilityTotalColoring.lean` — 20 constructive `Init`-only Lean 4.36.0 theorems (`ALL_ZERO_BAD` axioms).
