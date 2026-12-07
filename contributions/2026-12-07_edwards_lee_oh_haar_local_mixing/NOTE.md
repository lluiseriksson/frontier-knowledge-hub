# Haar local mixing for transverse subgroups (arXiv:2611.20681)

- **Authors:** Sam Edwards, Minju Lee, Hee Oh (`math.DS`, `math.GT`, `math.NT`)
- **Pure-stdlib zero-float verifier:** [verify_edwards_lee_oh_haar_local_mixing.py](verify_edwards_lee_oh_haar_local_mixing.py) — `120/120` exact-Q checks pass (`CERT_SHA256=4231b6105436283eca40b202672757817f4b2396d1bcb875db3def447b7cfb7d`).
  - Verifies exact Cartan positive-root sums $2\rho_\theta$ for Borel and parabolic Levi subsets in $\mathrm{SL}_d(\mathbb{R})$ ($d=2..5$), the exponential tangent factorization $(2\rho_\theta - \psi)(tu + \sqrt{t}\,v)$ for $v \in \ker \psi$ (`thm.haar`, `cor.vol`), and linear $\theta$-regularity inequalities (`eq.rc`).
- **Lean 4.36.0 kernel:** [EdwardsLeeOhHaarLocalMixing.lean](lean/EdwardsLeeOhHaarLocalMixing.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
