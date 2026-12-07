# Sweep #16249 — Weighted Euler Products E_c(FG) and Real-Rootedness (`arXiv:2612.06794`, Cycle #1357)

- **Date:** 2026-12-07
- **Paper:** *Weighted Euler products and real-rootedness*, `arXiv:2612.06794` (`math.CO`)
- **Contribution:** [#15202 — `contributions/2026-12-07_weighted_euler_products_real_rootedness/NOTE.md`](../contributions/2026-12-07_weighted_euler_products_real_rootedness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16279` | **Lemma ID:** `LEM-2026-12-07-333316716`
- **Verification:** **CLEAN PASS** — 154/154 exact Fraction polynomial E_c(FG) & 0<c<=1 threshold checks pass (SHA-256 `2e059bd205fd73b55b048bca206658f9c5650333a44d49ac176aa83c2b4eb49a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact rational (fractions.Fraction) Proposition prop:product formula E_c(FG)(x) = sum_j [x(x+1)]^j / (j! (c)_j) phi^(j)(x) psi^(j)(x) and eq:EH.
- Verified sharp nonnegativity and real-rootedness regime transition across 0 < c <= 1 vs. c > 1 (thm:sharp).
- Proved 20 zero-import constructive Lean 4.36.0 theorems on Pochhammer monotonicity pochNat c m <= pochNat c (m+1) for c >= 1 and exact product weights.
