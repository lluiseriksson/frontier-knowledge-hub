# Sweep #19252 — Squarefree McCranie Phi-Sigma Jumps & Three-Prime Prouhet-Tarry-Escott Family (`arXiv:2612.11267`, Cycle #1690)

- **Date:** 2026-12-08
- **Paper:** *Simultaneous jumps of the totient and sum-of-divisors functions at squarefree integers*, `arXiv:2612.11267` (`Elementary & Analytic Number Theory (math.NT)`)
- **Contribution:** [#17861 — `contributions/2026-12-08_totient_sigma_squarefree_jumps/NOTE.md`](../contributions/2026-12-08_totient_sigma_squarefree_jumps/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19282` | **Lemma ID:** `LEM-2026-12-08-333317049`
- **Verification:** **CLEAN PASS** — python -W error verify_totient_sigma_squarefree_jumps.py -> CHECKS=29/29, OVERALL: ALL PASS; lean -DwarningAsError=true TotientSigmaSquarefreeJumps.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `14f17de9bcf557a3bc5c83399366804a7bb4aca6234e85132d5efc8302ea1caa`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact exhaustive verification across n<=30000 proving every squarefree composite solution with 8 nmid h reduces to n=p(p+2a), h=a^2-b^2>=12 (h=12 gives McCranie n=p(p+8) === 65 mod 72)
Exact verification of all 3-prime pairs (n, n+h) satisfying h=bcf with 32|h, h>=320, minimal pair (7337, 7657) = (11*23*29, 13*19*31), and A383393 family [11, 5639, 5849]
Formalized semiPhi/semiSigma sum conservation, jump parameter identity, and Prouhet-Tarry-Escott symmetric shift sums across 20 Lean 4.36.0 theorems
