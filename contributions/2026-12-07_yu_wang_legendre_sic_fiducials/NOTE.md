# Argument Legendre fiducials for Weyl-Heisenberg SICs (arXiv:2612.07706)

- **Authors:** Runze Yu, Zhiyuan Wang (`quant-ph`)
- **Pure-stdlib zero-float verifier:** [verify_yu_wang_legendre_sic_fiducials.py](verify_yu_wang_legendre_sic_fiducials.py) — `62/62` exact-Q checks pass (`CERT_SHA256=2a9cb0410e66e5a9417c97d9fb85323364142e855476bfed28d21fd94276e53e`).
  - Verifies exact SIC normalization $A^2 = (1 - 1/s)/p,\, B^2 = (1 + (p-1)/s)/p$ in $\mathbb{Q}(\sqrt{p+1})$ for $p \in \{3, 7, 19\}$, $p=3$ overlap polynomial factorization $8(c+1)(2c^2-1)$, Jacobsthal autocorrelation $-1$, and the $p \equiv 1 \pmod 4 \implies p = n^2 - 1$ non-existence obstruction for all primes $p > 3$ (`th:main`).
- **Lean 4.36.0 kernel:** [YuWangLegendreSicFiducials.lean](lean/YuWangLegendreSicFiducials.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
