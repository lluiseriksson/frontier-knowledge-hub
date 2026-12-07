# The Triangle Case of the Balogh–Kostochka–Treglown Conjecture and a Directed Extension (arXiv:2612.07708)

- **Authors:** Mingkai Li, Lin-Peng Zhang (`math.CO`)
- **Pure-stdlib zero-float verifier:** [verify_li_zhang_bkt_triangle_factor.py](verify_li_zhang_bkt_triangle_factor.py) — `35/35` exact exhaustive graph, digraph, and extremal counterexample checks pass (`CERT_SHA256=8b2c5645fde7466b6ea79957f3df3d8268a631f3dfa7fcee438b2e5c8eb31a20`).
  - Exhaustively verifies `thm:intro-triangle-factor` ($d_i \ge m+i$ for $1 \le i < m$, $d_{m+1} \ge 2m$) across all $8$ graphs on $n=3$ and all $32{,}768$ labeled graphs on $n=6$, and verifies the directed transitive-triangle $T_3$-factor theorem across all $64$ labeled digraphs on $n=3$ and ordered/bidirected constructions on $n=6,9,12$.
  - Verifies sharpness of $K_{m+1,m,m-1}$ for $m=2,3,4$ (all $i<m$ bounds hold, $d_{m+1}=2m-1$ misses by $1$, neither a $K_3$-factor nor a bidirected $T_3$-factor exists).
- **Lean 4.36.0 kernel:** [LiZhangBktTriangleFactor.lean](lean/LiZhangBktTriangleFactor.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
