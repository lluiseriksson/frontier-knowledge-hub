# Sweep #15293 — Solving the index problem for (curved) BGG sequences (`arXiv:2406.07033`, Cycle #1291)

- **Date:** 2026-12-07
- **Paper:** *Solving the index problem for (curved) Bernstein-Gelfand-Gelfand sequences*, `arXiv:2406.07033` (`math.DG`)
- **Contribution:** [#14295 — `contributions/2026-12-07_goffeng_bgg_sequence_index/NOTE.md`](../contributions/2026-12-07_goffeng_bgg_sequence_index/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15323` | **Lemma ID:** `LEM-2026-12-07-333316650`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`364/364` exact-Q checks, SHA-256 `9c5dc53f...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `9c5dc53f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 364 exact integer/rational checks on Kostant Hasse representatives W^P in S_3 and S_4, dot-action orbits, and BGG alternating dimension sums.
Confirmed exact S_3 and S_4 Poincare polynomial factorizations and sl_3 braid identities on fundamental weights.
Formalized 20 zero-axiom Lean 4.36.0 theorems proving Weyl reflection involutivity, braid identities, Poincare factorizations, and universal sl_3 Euler cancellation.
