# Sweep #14833 — FI-Module Regularity via Delta^a (`arXiv:2406.08260`, Cycle #1276)

- **Date:** 2026-12-07
- **Paper:** *Regularity of an FI-module via the derivative functor*, `arXiv:2406.08260` (`math.KT`)
- **Contribution:** [#13870 — `contributions/2026-12-07_bahran_fi_regularity_derivative/NOTE.md`](../contributions/2026-12-07_bahran_fi_regularity_derivative/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14863` | **Lemma ID:** `LEM-2026-12-07-333316635`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`216/216` exact Fraction FI-resolution & Theorem 1.4 piecewise bound checks, SHA-256 `c33292fe...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `c33292fe`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact Delta^a(M(d)) cokernel ranks against falling factorials and computed exact homology of M(2)->M(1)->M(0)->Z_0 under iterated Delta^a (a=0..3) confirming width_1(Z_0)=1.
Exhaustively checked Theorem 1.4 sharp piecewise regularity formulas against Ramos-Nagpal-Sam width_1 bounds across all (i, a, b) in [1..4] x [-1..5]^2.
Formalized 20 zero-axiom Lean 4.36.0 theorems for maxWidthPos/maxRegPos equivalence, piecewise comparison bounds, Inj(d, n) vanishing, and Pascal Delta(M(2)) identity.
