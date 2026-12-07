# Solving the index problem for (curved) Bernstein-Gelfand-Gelfand sequences (arXiv:2406.07033)

- **Author:** Magnus Goffeng (`math.DG`, `math.OA`)
- **Pure-stdlib zero-float verifier:** [verify_goffeng_bgg_sequence_index.py](verify_goffeng_bgg_sequence_index.py) — `364/364` exact-Q checks pass (`CERT_SHA256=9c5dc53f0f83c375559548a5c86824ef70ebc9f8a1c4674ceb8a3dda8b4f5732`).
  - Verifies the algebraic and geometric BGG sequence index theorems (`thm:inadonad9`, `thm:knlkanlknad`, `thm:inadonad9geo`), Kostant's Hasse sub-Weyl coset representatives $W^P$, dot-action reflection weights and $\mathfrak{sl}_3$ Weyl dimension alternating-sum Euler characteristic cancellations, and Poincaré polynomial factorizations for $S_3$ and $S_4$.
- **Lean 4.36.0 kernel:** [GoffengBggSequenceIndex.lean](lean/GoffengBggSequenceIndex.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
