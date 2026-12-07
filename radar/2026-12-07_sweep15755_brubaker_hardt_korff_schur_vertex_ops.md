# Sweep #15755 — Vertex Operators for Schur and Schur Q-Functions (`arXiv:2612.07760`, Cycle #1308)

- **Date:** 2026-12-07
- **Paper:** *Vertex operators for Schur and Schur's Q-functions via exactly solvable lattice models*, `arXiv:2612.07760` (`math.CO`)
- **Contribution:** [#14733 — `contributions/2026-12-07_brubaker_hardt_korff_schur_vertex_ops/NOTE.md`](../contributions/2026-12-07_brubaker_hardt_korff_schur_vertex_ops/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15785` | **Lemma ID:** `LEM-2026-12-07-333316667`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`54/54` exact-Q checks, SHA-256 `0c0016d8...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `0c0016d8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 54 exact rational checks on twisted Heisenberg Q-series inverses, exponential-logarithm (1+t)/(1-t) expansions, and Giambelli determinants.
Confirmed Bernstein VOA CAR mode orthogonality and Jacobi-Trudi evaluations for partitions (3,2) and (3,2,1).
Formalized 20 zero-axiom Lean 4.36.0 theorems proving series inversion to order 8, Giambelli 2x2 and 3x3 determinant identities, and Pieri rules.
