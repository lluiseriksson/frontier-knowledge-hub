# The injectivity of the Kudla--Millson lift on unitary Shimura varieties (arXiv:2611.21692)

- **Author:** Hanyu Yao (`math.NT`, `math.AG`)
- **Pure-stdlib zero-float verifier:** [verify_yao_kudla_millson_unitary_shimura.py](verify_yao_kudla_millson_unitary_shimura.py) — `26/26` exact-Q checks pass (`CERT_SHA256=e318e1cdef203d65849e884868e7844b701e2b2df105ab93da2ec161f2cb9252`).
  - Verifies averaging projectors $P_{\mathcal{U}} = \frac{1}{|\mathcal{U}|} \sum_{u \in \mathcal{U}} \rho_L(u)$ over $\mathcal{O}_K^\times$ (`thm:introKMKernel`, $\ker \Lambda_{\mathrm{U}} = \ker P_{\mathcal{U}}$) for $K \notin \{\mathbb{Q}(i), \mathbb{Q}(\sqrt{-3})\}$ vs cyclic $4$-/$6$-unit twists, Heegner Picard rank $1 + \dim S_{n+1,\rho_L}^{\mathcal{U}}$ (`cor:introHeegnerPicardDimension`), even unimodular $2U$ splitting, and finite Schwartz Weil symmetry (`prop:finiteSchwartzModel`).
- **Lean 4.36.0 kernel:** [YaoKudlaMillsonUnitaryShimura.lean](lean/YaoKudlaMillsonUnitaryShimura.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
