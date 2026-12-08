# Infinite deletions from asymptotic bases (`arXiv:2612.11282`)

- **Cycle:** `#1870` | **Contrib:** `#18381` | **Sweep:** `#19877`
- **Opportunity ID:** `OPP-2026-12-08-19907`
- **Domain:** `Additive Combinatorics & Number Theory (math.CO)`
- **Python Verifier (`-W error`):** [`verify_infinite_deletions_asymptotic_bases.py`](./verify_infinite_deletions_asymptotic_bases.py) — `CHECKS=23`, `OVERALL: ALL PASS`, `CERT_SHA256=f9293b152b41aa6c123ef40e328431b50ac341be93d7f8c5e25ed5daadb333a1`
- **Lean 4.36.0 Module:** [`lean/InfiniteDeletionsAsymptoticBases.lean`](./lean/InfiniteDeletionsAsymptoticBases.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Constructs exact order-k asymptotic bases A_k whose infinite subsets all contain 3-element obstructions breaking Sigma_{<= k+1}(A_k \ D) via shifted sumset bijections.

- Verified exact shift bijection n in Sigma_{<=j}(A\D) <=> n+j in j*(S_A\(D+1)), Sidon prefix gap destruction under 3-deletion, and balanced pair densities in [0.4L, 0.6L]
- Formalized 20 Init-only Lean 4.36.0 theorems for shift-sumset addition, 39/10 -> 11/4 balanced threshold dominance, and symmetric midpoint bounds (ALL_ZERO_BAD)
