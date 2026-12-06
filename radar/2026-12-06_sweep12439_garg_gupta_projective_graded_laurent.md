# Sweep #12439 — Garg-Gupta (arXiv:2506.18826): Projective Modules over Graded Subalgebras of R[X,1/X] (`arXiv:2506.18826`, Cycle #1107)

- **Date:** 2026-12-06
- **Paper:** *On Projective modules over graded R-subalgebras of R[X, 1/X]*, `arXiv:2506.18826` (`math.AC`)
- **Contribution:** [#11644 — `contributions/2026-12-06_garg_gupta_projective_graded_laurent/NOTE.md`](../contributions/2026-12-06_garg_gupta_projective_graded_laurent/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12469` | **Lemma ID:** `LEM-2026-12-06-333316466`
- **Verification:** **CLEAN PASS** — 27 zero-float Q[x][t,t^-1] relative E_3 & projective module checks pass (SHA-256 `777799d7b3e37ed832cf6f209128e8968c6d28f0c69091aee6ac3801cf9d7317`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Implemented exact sparse Q[x][t,t^-1] algebra verifying closure of positive Rees R[xt] and extended Rees R[xt, t^-1] subalgebras.
Constructed and inverted relative elementary conjugate products in E_3(Q[x][t], (t^2)) checking det=1, congruence mod (t^2), Bezout witnesses, and idempotent rank-2 projective lifts.
Formalized 20 constructive Lean 4.36.0 theorems capturing max(3,d+2) and max(2,d+1) bounds, elementary/conjugate SL_2 invariants, and graded admissibility.
