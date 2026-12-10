# Tight correlation bound for Majority (`arXiv:2612.09371`)

- **Cycle:** `#2977` | **Contrib:** `#24122` | **Sweep:** `#26768`
- **Opportunity ID:** `OPP-2026-12-10-26673`
- **Domain:** `Computational Complexity & Boolean Analysis (cs.CC)`
- **Python Verifier (`-W error`):** [`verify_tight_majority_corr.py`](./verify_tight_majority_corr.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fc2f3b6475524db9b0ec96bec14e106596750cebe6b57eac12a2d983acb205c0`
- **Lean 4.36.0 Module:** [`TightMajorityCorrelation.lean`](./TightMajorityCorrelation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ballot subset counts comb(n, j) - comb(n, j-1) lem:ballot, Lucas binomial parity comb(2^m + b, b) == 1 mod 2 eq:binomial-parity, and Majority mistake ratio product bound 1 - M/B <= d*(g+d)/(n-k+1) <= 2*d*(g+d)/n thm:main.

- Verified 3 exact-Q/combinatorial suites covering ballot counts, Lucas dyadic binomial parity for m=1..4, and exact M/B union upper bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including mistake_ratio_step_lt_one, union_bound_denom_compare, and product_union_bound_two (ALL_ZERO_BAD)
