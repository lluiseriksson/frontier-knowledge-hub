# Erdos Problem #881 has a negative answer at order 17 (arXiv:2612.07791)

- **Authors:** Max Guillabert, C. Camelo (`math.CO`, `math.NT`)
- **Pure-stdlib zero-float verifier:** [verify_guillabert_camelo_erdos881_order17.py](verify_guillabert_camelo_erdos881_order17.py) — `265/265` exact integer checks pass (`CERT_SHA256=aaff49a5daf5a63d1b4ed3c45632ade4914aebc41a9de0c4a312a6bf4b2788d5`).
  - Verifies $B_5$ Sidon-5 multiset sum uniqueness and greedy growth $x > 5y$ (`lem:b5`), plus exact base-$20$ private-target separation $n_a = 17a \in 17 A \setminus 18(A \setminus \{a\})$ modeling Theorem `thm:main` & Corollary `cor:main`.
- **Lean 4.36.0 kernel:** [GuillabertCameloErdos881Order17.lean](lean/GuillabertCameloErdos881Order17.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
