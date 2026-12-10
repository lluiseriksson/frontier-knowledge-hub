# An explicit relative lower bound for the height (`arXiv:2612.08848`)

- **Cycle:** `#3183` | **Contrib:** `#25438` | **Sweep:** `#28309`
- **Opportunity ID:** `OPP-2026-12-10-28214`
- **Domain:** `Number Theory (math.NT)`
- **Python Verifier (`-W error`):** [`verify_explicit_relative_height.py`](./verify_explicit_relative_height.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b650a58430e5acccc9418a8c24b242cdd3c1f751cd4197a4eabbf7d12bcce506`
- **Lean 4.36.0 Module:** [`ExplicitRelativeHeight.lean`](./ExplicitRelativeHeight.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies explicit Amoroso-Zannier/Dobrowolski constant threshold inequality eq:res1 against c = 1.4e42, degree-10 self-reciprocal Lehmer polynomial symmetry and evaluations +-1, and ramified prime subgroup H_p bound lem:H_p.

- Verified 3 exact-Q Diophantine height suites confirming 1/(2C^4) >= c^{-1}*(lld/ld) threshold, Lehmer palindrome symmetry P(1)=-1, P(-1)=1, and |H_p| >= min(e_p, p)
- Formalized 20 Init-only Lean 4.36.0 theorems including relative_height_c_condition, lehmer_poly_eval_one, and galois_degree_divides (ALL_ZERO_BAD)
