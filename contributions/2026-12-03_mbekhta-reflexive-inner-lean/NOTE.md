# Mbekhta Problems 2 & 3 (Reflexive Inner Inverses): Constructive Lean 4 Zero-Axiom [] Universal Reflexive Inner-Inverse Idempotent Projections ((TS)^2 = TS & (ST)^2 = ST), Symmetry & Constructive k < q vs k >= q Attainment Dichotomy

- **Original Paper:** Yaashaa Golovanov, [arXiv:2612.01312](https://arxiv.org/abs/2612.01312)
- **Date (UTC):** 2026-12-03T15:43:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5b8c1cabac955eec`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_mbekhta_reflexive_inner.py`](src/verify_mbekhta_reflexive_inner.py), [`lean/MbekhtaReflexiveInner.lean`](lean/MbekhtaReflexiveInner.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yaashaa Golovanov ([arXiv:2612.01312](https://arxiv.org/abs/2612.01312), *On two further problems of Mbekhta: hyper-range invariance and prescribed spectral radii*) resolves Mbekhta's Problems 2 and 3 negatively and proves exact radius-one attainment for (A^m)^{(+)q} with k added zero directions occurs iff k >= q.

## Our Verified Contribution

1. **Zero-Axiom `[]` Universal Reflexive Inner-Inverse Idempotent Projections (`T*S*T = T ∧ S*T*S = S -> (T*S)^2 = T*S ∧ (S*T)^2 = S*T`), Zero-Axiom `[]` Reflexive Symmetry & Constructive `k < q ∨ q <= k` Dichotomy (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves core generalized-inverse algebra.
2. **Exact-Q `2×2` Rank-1 Reflexive Inner Inverse & 40-Case `(k, q)` Threshold Audit (Python `0/0/0`):** checks exact `TST = T`, `STS = S`, idempotents, and `40/40` pairs.
