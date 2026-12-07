# Universal Codimension Two Cycle on a Very General Cubic Threefold (arXiv:2509.06013)

- **Author:** Kalyan Banerjee (`math.AG`)
- **Pure-stdlib zero-float verifier:** [verify_banerjee_cubic_threefold_prym.py](verify_banerjee_cubic_threefold_prym.py) — `43/43` exact checks pass (`CERT_SHA256=08d26d57861bed21f3f9acffe07ac02da458029059ab690262fa721823a6b10d`).
  - Verifies the Jacobian ring Hilbert polynomial $(1+t)^5$, Griffiths primitive Hodge numbers ($h^{2,1}=5$), Betti numbers `[1,0,1,10,1,0,1]`, Chern adjunction class $c(T_X) = 1+2h+4h^2-2h^3$ giving $\chi_{\mathrm{top}}(X) = 3(-2) = -6$, Riemann-Hurwitz Prym dimension $\dim P_X = 11 - 6 = 5$, Poincaré class degrees ($4! = 24$, $5! = 120$), and Mumford-Roitman torsion contraction $n^3 - n^2 = 0, n^2 - n = 0 \implies n = 1$.
- **Lean 4.36.0 kernel:** [BanerjeeCubicThreefoldPrym.lean](lean/BanerjeeCubicThreefoldPrym.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
