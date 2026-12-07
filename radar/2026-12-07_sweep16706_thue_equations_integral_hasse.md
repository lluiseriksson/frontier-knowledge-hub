# Sweep #16706 — Thue Binary-Form Lattice Counting & Integral Hasse Failures (`arXiv:2612.07466`, Cycle #1369)

- **Date:** 2026-12-07
- **Paper:** *Thue equations over Q and imaginary quadratic fields: small solutions, failures of the integral Hasse principle and the 100% conjecture on average*, `arXiv:2612.07466` (`math.NT`)
- **Contribution:** [#15629 — `contributions/2026-12-07_thue_equations_integral_hasse/NOTE.md`](../contributions/2026-12-07_thue_equations_integral_hasse/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16736` | **Lemma ID:** `LEM-2026-12-07-333316728`
- **Verification:** **CLEAN PASS** — 138/138 exact Fraction Z/Z[i] packing, Z[x,y] factoring & cubic-form counts pass (SHA-256 `ed8b26445e4f7ef53a2b9ad7fed8792edade079782167ced340e0b832a0a2620`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified Lemma lem:packing lattice ball counts <= (2r+1)^d and residue-class bounds <= 3^d in Z and Z[i].
- Verified Lemma lem:factor exact binary form divisibility B(x,y) = (u_2 x - u_1 y)E(x,y) over Z[x,y] across degrees n=3,4,5.
- Exhaustively enumerated all 81 cubic integer forms F in [-1,1]^4 confirming Lemma lem:lattice counts <= (4nX/R+1)^n (uniqueness for R > 2nX) and Lemma lem:two pair counts <= (2X+1)^(n-1), plus 20 zero-axiom constructive Lean 4.36.0 theorems.
