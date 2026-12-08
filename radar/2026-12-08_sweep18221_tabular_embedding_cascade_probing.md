# Sweep #18221 — Cascade Probing and Privacy Cliff in Tabular Foundation Embeddings (`arXiv:2612.09163`, Cycle #1549)

- **Date:** 2026-12-08
- **Paper:** *Auditing Privacy Leakage in Tabular Foundation Model Embeddings*, `arXiv:2612.09163` (`Machine Learning Security & Information Theory / Privacy Auditing (cs.CR, cs.LG)`)
- **Contribution:** [#17049 — `contributions/2026-12-08_tabular_embedding_cascade_probing/NOTE.md`](../contributions/2026-12-08_tabular_embedding_cascade_probing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18251` | **Lemma ID:** `LEM-2026-12-08-333316908`
- **Verification:** **CLEAN PASS** — python -W error verify_tabular_embedding_cascade_probing.py -> CHECKS=108/108, OVERALL: ALL PASS; lean -DwarningAsError=true TabularEmbeddingCascadeProbing.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `02f0d0112419d53013fc909862c6cfa8774d5e6755fc4813da05e39875a3cec5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact unimodular block-shear equivalence [[I, -I], [0, I]] (det = +1) proving information conservation of Differential Query residual [z_rec - z_base; z_base]
Exact rational probability verification of full permutation chain rule P(x_sens | C) = prod_t P(a_{pi_t} | C, a_{pi_1..t-1}) across all S_3 orderings
Exact Bayes-MAP Privacy Cliff monotonicity inequality max(a+c, b+d) <= max(a,b) + max(c,d) and greedy O(S^2) vs exhaustive S! strategy discovery bounds
