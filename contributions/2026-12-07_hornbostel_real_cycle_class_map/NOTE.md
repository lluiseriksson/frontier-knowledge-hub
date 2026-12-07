# A few computations about the real cycle class map in low dimensions (arXiv:2405.14348)

- **Author:** Jens Hornbostel (`math.KT`, `math.AG`, `math.AT`)
- **Pure-stdlib zero-float verifier:** [verify_hornbostel_real_cycle_class_map.py](verify_hornbostel_real_cycle_class_map.py) — `119/119` exact-Q checks pass (`CERT_SHA256=4cd3ccd6f8da49ed0dfd7b240d7ff4b33b01fdfd572185a2cbb4d2cd0c60e656`).
  - Verifies the Bockstein/Milnor-Witt diagram chase (`keylemmarefined`, `betterbound`) linking integral cycle class surjectivity $c_{\mathbb{R}}^{d-1}$ to Borel-Haefliger mod-$2$ reductions $c_{BH}^{d-1}$, proving all $2$-multiples are algebraic and $\mathrm{coker}(c_{\mathbb{R}}^{d-1})$ is strictly $2$-torsion, alongside $\mathbb{R}P^2$, $M$-curve elliptic, $\mathbb{A}^2 \setminus \{0\}$, Enriques, and K3 models.
- **Lean 4.36.0 kernel:** [HornbostelRealCycleClassMap.lean](lean/HornbostelRealCycleClassMap.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
