# Explicit higher order MDS codes of dimension three in every characteristic (arXiv:2612.07795)

- **Authors:** Edwin Feneux, Alessandro Neri, Paolo Santonastaso (`cs.IT`, `math.CO`)
- **Pure-stdlib zero-float verifier:** [verify_feneux_neri_santonastaso_mds3_codes.py](verify_feneux_neri_santonastaso_mds3_codes.py) — `30/30` exact finite-field checks pass (`CERT_SHA256=b592f50c7364fbcf848b41b887d0a1c2c577a32d4dbed8d645e0d903ff883316`).
  - Verifies the involution-determinant characterization `lem:RS` / `def:inv`, lower bound `prop:lower` ($q \ge \binom{n-2}{2} + 1$), Theorem `thm:main` lengths $n_q$ in odd and even characteristic, irreducible cubic extension checks ($\mathbb{F}_{5^3}, \mathbb{F}_{3^3}$), and explicit size-6 involution-free evaluation sets vs arithmetic-progression counterexample.
- **Lean 4.36.0 kernel:** [FeneuxNeriSantonastasoMds3Codes.lean](lean/FeneuxNeriSantonastasoMds3Codes.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
