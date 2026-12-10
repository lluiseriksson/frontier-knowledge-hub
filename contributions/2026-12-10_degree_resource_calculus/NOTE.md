# A Resource Calculus for Degree Regulations (`arXiv:2612.08776`)

- **Cycle:** `#3206` | **Contrib:** `#25461` | **Sweep:** `#28332`
- **Opportunity ID:** `OPP-2026-12-10-28237`
- **Domain:** `Logic in Computer Science / Software Engineering (cs.LO; cs.CY; cs.SE)`
- **Python Verifier (`-W error`):** [`verify_degree_resource_calculus.py`](./verify_degree_resource_calculus.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=cf0c2f7d14c1d92216f086cb893c13c9d8a4f11fdc8334192e0505c8ee9f3b2b`
- **Lean 4.36.0 Module:** [`DegreeResourceCalculus.lean`](./DegreeResourceCalculus.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies separating conjunction commutativity/associativity on course footprints lem:seplaws/lem:poolsound, allowance credit windows m <= Gamma(W|_P) <= M and term load L_max (L3), and injective equivalence lifting lem:lift.

- Verified 3 exact resource-calculus suites confirming disjoint course pool separation, credit allowance window gamma=5, and injective course equivalence lifting
- Formalized 20 Init-only Lean 4.36.0 theorems including allowance_credit_window, regroup_pair_total, and exactly_m_credits_sandwich (ALL_ZERO_BAD)
