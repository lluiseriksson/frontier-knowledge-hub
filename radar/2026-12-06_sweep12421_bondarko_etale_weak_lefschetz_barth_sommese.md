# Sweep #12421 — Bondarko (arXiv:2507.06816): General Etale Weak Lefschetz, Barth & Sommese Theorems (`arXiv:2507.06816`, Cycle #1089)

- **Date:** 2026-12-06
- **Paper:** *Some general etale Weak Lefschetz-type theorems*, `arXiv:2507.06816` (`math.AG`)
- **Contribution:** [#11625 — `contributions/2026-12-06_bondarko_etale_weak_lefschetz_barth_sommese/NOTE.md`](../contributions/2026-12-06_bondarko_etale_weak_lefschetz_barth_sommese/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12451` | **Lemma ID:** `LEM-2026-12-06-333316448`
- **Verification:** **CLEAN PASS** — 509 zero-float exact-Q/Z checks pass (SHA-256 `1d09b8d4b3ef410d1858480082247483b4dd713deebe110450bdd9773c177540`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified generalized Barth threshold w = min(d+k-d_v-N, 2d-N+1), specializing to 2d-N+1 for V=P^N and Sommese d-r for ample rank-r zero loci.
Verified equational excess monotone degradation d - r - e and coprime-char Z/nZ coefficient invertibility.
Formalized 20 zero-Classical.choice Lean 4.36.0 theorems checking Barth ambient drops, Sommese bounds, and (P^N)^q diagonal codimensions.
