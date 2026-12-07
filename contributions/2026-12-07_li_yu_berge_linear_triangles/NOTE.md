# Turán numbers for Berge linear triangles in hypergraphs (arXiv:2612.07461)

- **Authors:** Binlong Li, Minghui Yu (`math.CO`)
- **Pure-stdlib zero-float verifier:** [verify_li_yu_berge_linear_triangles.py](verify_li_yu_berge_linear_triangles.py) — `33/33` exact Berge-$C_3^{+r}$ search, extremal blowup, and Frankl–Füredi checks pass (`CERT_SHA256=8358320a560f06095ba6fa74b45520349f47020189acba855787ccad6ef64180`).
  - Verifies the exact exponent formula $\alpha(r, k)$ of Theorem `thm:main` including the anomaly $\alpha(3, 6) = 3$.
  - Verifies $4$-uniform pair-blowup bipartite hypergraphs (`n=8,12,16`) are $\mathcal{B}(C_3)$-free (hence $\mathcal{B}(C_3^+)$-free) with $n^2/16$ edges and weighted sum $\sum (|e|-2) = n^2/8$ (`thm:G`, `cor:G`), verifies $3$-uniform pair-singleton constructions achieving $n^2/8$ edges, and checks positive $C_3^{+1}, C_3^{+2}$ detections plus star bounds (`thm:FF`).
- **Lean 4.36.0 kernel:** [LiYuBergeLinearTriangles.lean](lean/LiYuBergeLinearTriangles.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
