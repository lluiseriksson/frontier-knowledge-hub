# Sweep #17180 — Likelihood of Likely Intersections in Shimura Varieties (`arXiv:2612.07478`, Cycle #1398)

- **Date:** 2026-12-07
- **Paper:** *On the likelihood of likely intersections*, `arXiv:2612.07478` (`math.NT/math.AG/math.LO`)
- **Contribution:** [#16068 — `contributions/2026-12-07_likelihood_of_likely_intersections/NOTE.md`](../contributions/2026-12-07_likelihood_of_likely_intersections/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17210` | **Lemma ID:** `LEM-2026-12-07-333316757`
- **Verification:** **CLEAN PASS** — 73/73 exact Torelli/Siegel codimension, Arithmetic Bezout & Sp_{2g}(Q) checks pass (SHA-256 `fdc0a6b3bddb94221c48d17b261f1ddfc3dcf0d37d86494c743383ec1e15a36c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact dimensions dim A_g = g(g+1)/2, dim M_g = 3g-3, Torelli codimension (g-2)(g-3)/2, and Mumford-Serre (g=4: 9+1=10), degree-6 Hilbert (g=6: 15+6=21), and C_3 (10+5=15) loci.
- Verified elliptic-factor A_{g-1} x A_1 intersection surplus 2g-2 >= 2 for all g >= 2 and Arithmetic Bezout Chow-height bounds (thm:arithbez).
- Verified exact Sp_{2g}(Q) symplectic transvection invariance for g in {2,3,4}, plus 20 zero-axiom constructive Lean 4.36.0 theorems.
