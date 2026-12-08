# Independence Sets and Non-Suslinian Continua (`arXiv:2612.11424`)

- **Cycle:** `#1820` | **Contrib:** `#18331` | **Sweep:** `#19827`
- **Opportunity ID:** `OPP-2026-12-08-19857`
- **Domain:** `Dynamical Systems & Continuum Theory (math.DS)`
- **Python Verifier (`-W error`):** [`verify_independence_sets_non_suslinian_continua.py`](./verify_independence_sets_non_suslinian_continua.py) — `CHECKS=48`, `OVERALL: ALL PASS`, `CERT_SHA256=0ac9b612cdd7108a92493aa727eca1cd7f48aa5a3f3c13de5d9230fbdf53d536`
- **Lean 4.36.0 Module:** [`lean/IndependenceSetsNonSuslinianContinua.lean`](./lean/IndependenceSetsNonSuslinianContinua.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves doubled independence-set hierarchies |F_k| = 2^{k+2}, F_{k+1} = F_k u (F_k + q_k) with q_k > diam(F_k), and Cantor pattern-avoidance labelings forcing non-Suslinian continua.

- Verified exact shift hierarchies F_0..F_5 up to |F_5|=128, strict diameter jumps, disjoint translates, and local binary block coverage on |F_3|=32
- Formalized 20 Init-only Lean 4.36.0 theorems for 2^{k+2} inductive doubling, shift-disjoint translates, and strict diameter growth under translates (ALL_ZERO_BAD)
