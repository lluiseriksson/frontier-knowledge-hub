# Universality for Random Graphs and Containers (`arXiv:2612.11595`)

- **Cycle:** `#1770` | **Contrib:** `#17941` | **Sweep:** `#19332`
- **Opportunity ID:** `OPP-2026-12-08-19362`
- **Domain:** `Combinatorics & Random Graphs (math.CO, math.PR)`
- **Python Verifier (`-W error`):** [`verify_universality_random_graphs_containers.py`](./verify_universality_random_graphs_containers.py) — `CHECKS=88`, `OVERALL: ALL PASS`, `CERT_SHA256=54894a24ec6c5bd515287221245a77f47d2e121b24bccb4e0240fc0d7766918d`
- **Lean 4.36.0 Module:** [`lean/UniversalityRandomGraphsContainers.lean`](./lean/UniversalityRandomGraphsContainers.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves sparse G(n,p) universality via container-based maximum-degree thresholds n^{-(delta+2)/(2 delta - 1)}, tight degeneracy bounds e(H) <= dv - d(d+1)/2, and star-cover separation.

- Verified exact 2-density m_2(H), strict max-degree container threshold dominance over JKV, tight d-degeneracy extremals, and star-cover edge separation n-1 < n(n-1)/2
- Formalized 20 Init-only Lean 4.36.0 theorems covering K_r edge factorization, m_2 boundary identities, and star-cover strict inequalities (ALL_ZERO_BAD)
