# Exact dg categories II: The Embedding Theorem (arXiv:2406.11226)

- **Author:** Xiaofa Chen (`math.CT`, `math.RT`)
- **Pure-stdlib zero-float verifier:** [verify_chen_exact_dg_embedding.py](verify_chen_exact_dg_embedding.py) — `32/32` exact-Q checks pass (`CERT_SHA256=96e39aa7b8e434eb3b7f78e2aedbc5541232ee09b2c8c46db0f5b749d25d3ca0`).
  - Verifies exact dg structure and $0$-Auslander correspondence on finite $2$-term projective complexes over $kA_2$ (`Thm A` / `main`, `Thm B` / `quot`), bilinear Euler form additivity on exact triangles $P_2 \to P_1 \to S_1$, Hom orthogonality, and Frobenius square-zero nilpotency.
- **Lean 4.36.0 kernel:** [ChenExactDgEmbedding.lean](lean/ChenExactDgEmbedding.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
