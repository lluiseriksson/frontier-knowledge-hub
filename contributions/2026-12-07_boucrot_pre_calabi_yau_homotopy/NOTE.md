# Homotopy theory of pre-Calabi-Yau morphisms (arXiv:2405.20854)

- **Author:** Marion Boucrot (`math.KT`)
- **Pure-stdlib zero-float verifier:** [verify_boucrot_pre_calabi_yau_homotopy.py](verify_boucrot_pre_calabi_yau_homotopy.py) — `82/82` exact-Q checks pass (`CERT_SHA256=3e7b20a36a222f5f516f428c42df4871571d98924241e63fa3b06d1da4721560`).
  - Verifies graded Lie/Gerstenhaber Jacobi identities, Borisov $L_\infty$-algebra Maurer-Cartan equivalence (`prop:A-inf-L-inf-borisov`), $\mathcal{L}[t, dt]$ polynomial gauge flow ODE invariance (`def:htpic-MC-elts`, `prop:htpy-equiv-rel`), and pre-Calabi-Yau cyclic doubling $A \oplus A^*[d-1]$ (`thm:main-article-1`, `thm:main`).
- **Lean 4.36.0 kernel:** [BoucrotPreCalabiYauHomotopy.lean](lean/BoucrotPreCalabiYauHomotopy.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
