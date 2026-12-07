# Sweep #14831 — Erdos' Last Equation Asymptotics (`arXiv:2611.20783`, Cycle #1274)

- **Date:** 2026-12-07
- **Paper:** *On Erdos' last equation*, `arXiv:2611.20783` (`math.NT`)
- **Contribution:** [#13868 — `contributions/2026-12-07_luca_pink_sandor_erdos_last_eq/NOTE.md`](../contributions/2026-12-07_luca_pink_sandor_erdos_last_eq/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14861` | **Lemma ID:** `LEM-2026-12-07-333316633`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`120/120` exhaustive ELE(n) search, Lemma 3 f_2(p)=3 & m=1 factorization checks, SHA-256 `34cd600f...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `34cd600f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Computed exact solution counts for n=2..14 (`[2,6,8,8,17,14,19,27,25,15,33,16,30]`) confirming m < n(n-1) holds strictly for all n >= 7 while equality occurs below 7.
Verified complete f_2(p) = 3 prime-divisible classification exhaustively through p=13 and checked all three parametric families up to p=97 alongside f(n) >= F(n+1) for n=2..60.
Formalized 20 zero-axiom Lean 4.36.0 theorems proving universal correctness of all three Lemma 3 families, universal m=1 factorization injection, and universal n^2 < 2^(n-1) for all n >= 7.
