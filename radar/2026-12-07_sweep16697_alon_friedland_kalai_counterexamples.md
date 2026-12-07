# Sweep #16697 — Alon-Friedland-Kalai Counterexamples (Z_6^15, 265 Vertices) (`arXiv:2612.06621`, Cycle #1360)

- **Date:** 2026-12-07
- **Paper:** *Counterexamples to the Alon--Friedland--Kalai conjecture*, `arXiv:2612.06621` (`math.CO`)
- **Contribution:** [#15620 — `contributions/2026-12-07_alon_friedland_kalai_counterexamples/NOTE.md`](../contributions/2026-12-07_alon_friedland_kalai_counterexamples/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16727` | **Lemma ID:** `LEM-2026-12-07-333316719`
- **Verification:** **CLEAN PASS** — 937/937 exact (Z/6Z)^15 DP zero-sumfreeness & Theorem thm:examples checks pass (SHA-256 `12b655ae95c9db0d67caad0a1a609b35630c294c2cfbccf17bbdc5930caf8f25`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Proved by exhaustive block-decomposed exact DP over (Z/6Z)^15 that the explicit 76-term sequence S (and automorphism image S') has 0 nonempty zero-sum subsequences (D(Z_6^15) >= 77 > 5*15 + 1).
- Verified every occurrence count and L1 weight in Table tab:term-weights across S and S'.
- Verified Theorem thm:examples families (44t+1, 221t), (471t+1, 2356t), and (547t+1, 2736t) hitting e(G) - 5v(G) = t - 5 > 0 for t >= 6 (265 vertices, 1326 edges) plus 20 zero-axiom constructive Lean 4.36.0 theorems.
