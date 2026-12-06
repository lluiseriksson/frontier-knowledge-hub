# Sweep #12436 — Brugalle-Wickelgren (arXiv:2506.17854): Quadratic Abramovich-Bertram Formula & Enriched Binomials (`arXiv:2506.17854`, Cycle #1104)

- **Date:** 2026-12-06
- **Paper:** *A quadratic Abramovich-Bertram formula*, `arXiv:2506.17854` (`math.AG`)
- **Contribution:** [#11641 — `contributions/2026-12-06_brugalle_wickelgren_quadratic_abramovich_bertram/NOTE.md`](../contributions/2026-12-06_brugalle_wickelgren_quadratic_abramovich_bertram/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12466` | **Lemma ID:** `LEM-2026-12-06-333316463`
- **Verification:** **CLEAN PASS** — 72 zero-float exact-GW(F_q)/GW(R) & Dehn-reflection checks pass (SHA-256 `04820e2f2f3cd5ade5bc9483fcf4afa6a875be0c3ef3a93e911fdb69b18c18c2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Recomputed the full GW(F_q) Pascal triangle (n<=6) and twisted enriched binomials 2, 5+<u>, 20, 69+<u> (j=1..4) from first-principles Galois+complement orbit trace sums.
Verified Proposition splitting identity for product etale algebras E x F, Del Pezzo (-2)-curve Dehn twist involutions s_gamma^2 = id, and GW(F_q)/GW(R) surgery rank invariance.
Formalized 20 constructive Lean 4.36.0 theorems proving GW(F_q) universality, GW(R) surgery jump identities, rank invariance, and Lorentzian Dehn norm preservation.
