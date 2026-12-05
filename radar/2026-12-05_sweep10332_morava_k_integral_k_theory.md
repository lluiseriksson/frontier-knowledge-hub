# Sweep #10332 — Integral Algebraic K-Groups of Connective Morava K-Theory k(n) & W(F_p-bar)/p^n (`arXiv:2607.21567`, Cycle #780)

- **Date:** 2026-12-05
- **Paper:** *On the integral algebraic K-theory of Morava K-theory*, `arXiv:2607.21567` (`Chromatic Algebraic K-Theory, Trace Methods & Morava K-Theory`)
- **Contribution:** [#9870 — `contributions/2026-12-05_morava_k_integral_k_theory/NOTE.md`](../contributions/2026-12-05_morava_k_integral_k_theory/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10362` | **Lemma ID:** `LEM-2026-12-05-333316139`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_morava_k_integral_k_theory.py`, `-W error`, 71 exact coprimality/cutoff/Lichtenbaum-period checks, sha256 `cb7de291c8b3a53466d0e0c167221ce6ad3c7f90e60ff88c356acf8341a7e4d9`) + Lean 4.36.0 (`MoravaKIntegralKTheory.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `cb7de291c8b3a53466d0e0c167221ce6ad3c7f90e60ff88c356acf8341a7e4d9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Integral Morava K-theory cardinalities (`mainthmevenvanish, overFpbar`): computes |K_j(k(n))| in infinitely many non-Eilenberg-MacLane degrees.
- Orbit filtration (`oddness`): proves relative TC^- and TP of F[x_{2m}] concentrate strictly in odd degrees.
- Witt truncations & Burnside extensions: proves even vanishing for W(F_p-bar)/p^n and computes relative K-orders via Land-Tamme squares.
