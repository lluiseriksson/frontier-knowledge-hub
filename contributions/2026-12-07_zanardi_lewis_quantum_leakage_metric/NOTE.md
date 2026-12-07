# Leakage between quantum observable algebras (arXiv:2612.07803)

- **Authors:** Paolo Zanardi, J. Karson Lewis (`quant-ph`, `math-ph`)
- **Pure-stdlib zero-float verifier:** [verify_zanardi_lewis_quantum_leakage_metric.py](verify_zanardi_lewis_quantum_leakage_metric.py) — `14/14` exact-Q checks pass (`CERT_SHA256=6ddf4276fc834edb1c81e329d6ffe1f753ab531aa86d0444cad4072d0fe31304`).
  - Verifies exact MASA leakage attainment on $M_2(\mathbb{C}) \otimes I_2 \subset M_4(\mathbb{C})$ (computational basis achieves $m_{\mathcal{A}} = 1/2$, Bell basis achieves $M_{\mathcal{A}} = 3/4$ with $\mathcal{A} \perp_0 \mathcal{B}_{\mathrm{Bell}}$, matching `thm:masarange` & `thm:bound`), arbitrary block-type inequalities, and squared triangle metric identities (`thm:leakagemetric`).
- **Lean 4.36.0 kernel:** [ZanardiLewisQuantumLeakageMetric.lean](lean/ZanardiLewisQuantumLeakageMetric.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
