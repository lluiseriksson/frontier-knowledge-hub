# Sweep #19877 — Infinite deletions from asymptotic bases (`arXiv:2612.11282`, Cycle #1870)

- **Date:** 2026-12-08
- **Paper:** *Infinite deletions from asymptotic bases*, `arXiv:2612.11282` (`Additive Combinatorics & Number Theory (math.CO)`)
- **Contribution:** [#18381 — `contributions/2026-12-08_infinite_deletions_asymptotic_bases/NOTE.md`](../contributions/2026-12-08_infinite_deletions_asymptotic_bases/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19907` | **Verifier SHA-256:** `f9293b152b41aa6c123ef40e328431b50ac341be93d7f8c5e25ed5daadb333a1`
- **Verification:** **CLEAN PASS** — `python -W error verify_infinite_deletions_asymptotic_bases.py` -> `CHECKS=23`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true InfiniteDeletionsAsymptoticBases.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact shift bijection n in Sigma_{<=j}(A\D) <=> n+j in j*(S_A\(D+1)), Sidon prefix gap destruction under 3-deletion, and balanced pair densities in [0.4L, 0.6L]
- Formalized 20 Init-only Lean 4.36.0 theorems for shift-sumset addition, 39/10 -> 11/4 balanced threshold dominance, and symmetric midpoint bounds (ALL_ZERO_BAD)
