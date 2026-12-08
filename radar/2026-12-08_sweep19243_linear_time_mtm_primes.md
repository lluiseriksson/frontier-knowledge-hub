# Sweep #19243 — Optimal Theta(N) Deterministic MTM Prime Sieve via Quartic-Field Carry Certification (`arXiv:2612.11356`, Cycle #1681)

- **Date:** 2026-12-08
- **Paper:** *Deterministic Enumeration of Primes in Linear Bit Time on Multitape Turing Machines*, `arXiv:2612.11356` (`Computational Complexity, Number Theory & Turing Machines (cs.CC, math.NT)`)
- **Contribution:** [#17852 — `contributions/2026-12-08_linear_time_mtm_primes/NOTE.md`](../contributions/2026-12-08_linear_time_mtm_primes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19273` | **Lemma ID:** `LEM-2026-12-08-333317040`
- **Verification:** **CLEAN PASS** — python -W error verify_linear_time_mtm_primes.py -> CHECKS=615/615, OVERALL: ALL PASS; lean -DwarningAsError=true LinearTimeMtmPrimes.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `6fb93fe9647fd2900f23cb2bcb8b75ebe6608d1bba6fbb677d6c4f436e33d390`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact F_2[[x]] verification of Harvey's quadratic-form identity H_1+H_2+H_3 = sum x^{m^2 p^nu} up to X=600 with nu>=2 XOR-cancellation cleanly recovering odd square-primes
Exact verification of Lemma lem:carry digit-sum carry defect E - sum d_j = (2^b - 1) * sum gamma_j across overflowing & clean base-2^b packings
Verification of odd squarefree quadratic-residue counts rho(U) = prod (p+1)/2, pure-Fraction log 2 tail bounds, and Bluestein chirp identities alongside 20 Lean 4.36.0 theorems
