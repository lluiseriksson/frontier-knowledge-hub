# Sweep #6486 — Farey Fraction Clusters With Polynomial Denominators And The Large Sieve (`arXiv:2611.38704`, Cycle #454)

- **Date:** 2026-12-05
- **Paper:** *Clusters of Farey fractions with polynomial denominators and the large sieve*, `arXiv:2611.38704` (`math.NT`)
- **Contribution:** [#6273 — `contributions/2026-12-05_farey_poly_clusters/NOTE.md`](../contributions/2026-12-05_farey_poly_clusters/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6511` | **Lemma ID:** `LEM-2026-12-05-333315814`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `77021ff5b6e9ad4abf9d10101f1375f824206cbe96d329ba485aeddf4eb08345`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked quadratic cluster fractions A^2/((gA)^2+1) and cubic flat residue class (1+2u)^3+5-8u^3 = 5 mod 8 plus Example ex:leading explicit coprime clusters for X^5+X+1 and X^4+X+1.
Exhaustively verified Lemma lem:sqrtZ root-class bound <= 2^(omega(s)+1) across all 1176 (s,h) pairs up to s=48 (and up to s=20 in Lean), plus Theorem main:squares crossover interval (11/4, 4).
Proved constructively in Int without axioms that u*a - v*q^2 = t^2 implies (t*qBar)^2 == -v (mod u), plus 20 zero-axiom Lean 4.36.0 theorems.
