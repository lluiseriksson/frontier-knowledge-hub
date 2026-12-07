# Sweep #14830 — Cubic Unit Godwin Spread Minima (`arXiv:2611.20930`, Cycle #1273)

- **Date:** 2026-12-07
- **Paper:** *Affine pairs of minimizing units in totally real non-Galois cubic fields*, `arXiv:2611.20930` (`math.NT`)
- **Contribution:** [#13867 — `contributions/2026-12-07_lu_affine_pairs_minimizing_units/NOTE.md`](../contributions/2026-12-07_lu_affine_pairs_minimizing_units/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14860` | **Lemma ID:** `LEM-2026-12-07-333316632`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`83/83` exact cubic-order trace, norm, Godwin spread & discriminant checks, SHA-256 `b65d1379...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `b65d1379`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustively verified Lemma 2.1 across 0 < t^2 - 3s <= 9 showing every irreducible cubic integer with S <= 9 has Galois square discriminant 49 or 81.
Checked Ennola (a=3..20), product (2<=a,b<=6), and midpoint (delta=+-1) cubic unit families plus exact D_K=247156 counterexample mod 11/19 obstructions and spread 952 minima.
Formalized 20 zero-axiom Lean 4.36.0 theorems proving spread invariance, (b-a)^2+3ab=a^2+ab+b^2, 952*Q(x,y)=(476x+70y)^2+741468y^2, inverse spread difference, and non-square Ennola disc bounds.
