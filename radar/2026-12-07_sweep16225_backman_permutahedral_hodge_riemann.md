# Sweep #16225 — Permutahedral Classes & Matroid Hodge-Riemann (`arXiv:2612.07842`, Cycle #1333)

- **Date:** 2026-12-07
- **Paper:** *Permutahedral classes and the Hodge-Riemann relations for matroids*, `arXiv:2612.07842` (`math.CO/math.AG`)
- **Contribution:** [#15178 — `contributions/2026-12-07_backman_permutahedral_hodge_riemann/NOTE.md`](../contributions/2026-12-07_backman_permutahedral_hodge_riemann/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16255` | **Lemma ID:** `LEM-2026-12-07-333316692`
- **Verification:** **CLEAN PASS** — 29/29 exact Feichtner-Yuzvinsky Chow-ring, extreme-h, flag, and M(K_4) checks pass (SHA-256 `f2ac837ac41afdac1250ed33c23c347ed64cd44c7da4c46768d40a4b92511203`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified lem:extreme-h rank-1 cancellation (h_F = 0) and def:admissible-flag exponent sums r - 2p + 1 across U_{3,4..7}, U_{4,6}, U_{5,7}.
- Verified exact Fraction Chow-ring intersection pairing deg(x_L^2)=-1, deg(x_p^2)=2-n, deg(alpha^2)=1, deg(x_p x_q)=0 on U_{3,n}.
- Verified graphic matroid M(K_4) rank-2 flat incidence (4 triangles + 3 matchings = 7 lines) and basis count 16.
