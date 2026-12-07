# Sweep #14813 — NilCoxeter Cohomology & Koszul Dual (`arXiv:2407.21175`, Cycle #1256)

- **Date:** 2026-12-07
- **Paper:** *The cohomology of the nilCoxeter algebra*, `arXiv:2407.21175` (`math.RA`)
- **Contribution:** [#13850 — `contributions/2026-12-07_benson_nilcoxeter_cohomology/NOTE.md`](../contributions/2026-12-07_benson_nilcoxeter_cohomology/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14843` | **Lemma ID:** `LEM-2026-12-07-333316615`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`27/27` checks, bar complex & quadratic algebra Z, SHA-256 `e4ede647...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `e4ede647`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified bar-complex Ext^k ranks over F_1000003 match 1/(1-t)^(n-1) for n=2 ([1,1,1,1,1]), n=3 ([1,2,3,4]), and n=4 ([1,3,6]).
Confirmed Benson quadratic interval relations z_{i,j} give Hilbert dimensions C(d+n-2,n-2) up to degree 6 (n=2..5) with overlap annihilation z_{1,2}z_{2,3}=0 and non-commutativity z_{1,3}z_{1,2} = -z_{2,3}z_{1,3}.
Verified 20 zero-axiom Lean 4.36.0 theorems covering Pascal binomial identities, Poincare ranks, PI degree doubling 2^(n-2), and containment reflection involutions.
