# Strongly A^1-invariant sheaves after F. Morel (arXiv:2406.11526)

- **Author:** Tom Bachmann (`math.AG`, `math.KT`)
- **Pure-stdlib zero-float verifier:** [verify_bachmann_strongly_a1_milnor_witt.py](verify_bachmann_strongly_a1_milnor_witt.py) — `1311/1311` exact-Q checks pass (`CERT_SHA256=7744aca783cfc1f4f10fe785a66a05080c2e7cfdc1e3edd4a06faa5310074964`).
  - Verifies the naive Milnor-Witt $K$-theory ring $K_n^{\mathrm{MW},\mathrm{naive}}(F)$ (Definition `naive-KMW`, Lemma `lemm:KMWn-basics`, Remark `rmk:KMW-extra-relations`), quadratic-form Grothendieck-Witt ring $GW(\mathbb{F}_p)$ identities, hyperbolic annihilation $\sigma \cdot h = 0$, logarithmic relation $[uv] - 1 = ([u]-1) + ([v]-1) + ([u]-1)([v]-1)$, and strongly $\mathbb{A}^1$-invariant sheaf gluing over small prime fields.
- **Lean 4.36.0 kernel:** [BachmannStronglyA1MilnorWitt.lean](lean/BachmannStronglyA1MilnorWitt.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
