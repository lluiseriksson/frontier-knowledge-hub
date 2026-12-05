# Sweep #8353 — LIRA Closed Convex Hulls & Local Projection (`arXiv:2611.37457`, Cycle #572)

- **Date:** 2026-12-05
- **Paper:** *Closed Convex Hulls for Linear Integer-Real Arithmetic*, `arXiv:2611.37457` (`Automated Reasoning / SMT & Program Analysis / Mixed Integer-Real Linear Arithmetic (LIRA)`)
- **Contribution:** [#8069 — `contributions/2026-12-05_lira_closed_convex_hulls_local_projection/NOTE.md`](../contributions/2026-12-05_lira_closed_convex_hulls_local_projection/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8383` | **Lemma ID:** `LEM-2026-12-05-333315932`
- **Verification:** **CLEAN PASS** — verify_lira_closed_convex_hulls_local_projection.py + LiraClosedConvexHullsLocalProjection.lean (20 theorems, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `34e5530e1fe6285d4ada7344f86112f8d292b2a0cf81cdf3a57028051b669aed`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified Lemma lem:small-model-integer-constraints across fractional integrality coefficients C: period D = 1/gcd(C) satisfies D*c_i in Z and exact modulo-D substitution invariance.
Exhaustively tested Defs. 1-3 local projection on mixed LIRA formulas verifying both Abstraction (witness satisfaction) and Universality (projected cube soundness), plus LRA strict eps virtual substitution.
Checked Figure 2 half-open polyhedron P_G integer points (y >= 0 forced by 8y > -5), recession rays (1,0) and (4,1), rational scaling lambda=3 ray closure, and LIA rounding 3x+2y>=3 across 4215 exact Fraction checks and 20 Lean 4.36.0 theorems.
