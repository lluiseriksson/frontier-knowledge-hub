# Sweep #12422 — Park (arXiv:2507.06754): Exact Elliptic Curve Counts over F_q(t) in Characteristics 2 & 3 (`arXiv:2507.06754`, Cycle #1090)

- **Date:** 2026-12-06
- **Paper:** *Exact counts of elliptic curves of bounded height over F_q(t) in characteristics 2 and 3*, `arXiv:2507.06754` (`math.NT`)
- **Contribution:** [#11626 — `contributions/2026-12-06_park_elliptic_curves_char2_3_height/NOTE.md`](../contributions/2026-12-06_park_elliptic_curves_char2_3_height/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12452` | **Lemma ID:** `LEM-2026-12-06-333316449`
- **Verification:** **CLEAN PASS** — 112 zero-float exact-Q/Z checks pass (SHA-256 `def7ba1b18404bfa4445e38b5e38c136e2349ec04111d6406a25347f90d5c599`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact rational/integer closed forms N^w(K,q^{12M}) and N(K,q^{12M}) across p in {2,3}, r=1..4, M=1..4 plus B=1, confirming integrality and Aut divisor denominators (12 in char 3, 24 in char 2).
Verified exact geometric identities alpha_m(q) = q*beta_m(q) and strict monotonicity N(K,B) >= 2 N^w(K,B).
Formalized 20 constructive Lean 4.36.0 theorems covering discriminant degree scaling, height-zero parity strata, and exponent ratios.
