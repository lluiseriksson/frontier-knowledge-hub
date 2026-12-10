# Sweep #28332 — A Resource Calculus for Degree Regulations (`arXiv:2612.08776`, Cycle #3206)

- **Date:** 2026-12-10
- **Paper:** *A Resource Calculus for Degree Regulations*, `arXiv:2612.08776` (`Logic in Computer Science / Software Engineering (cs.LO; cs.CY; cs.SE)`)
- **Contribution:** [#25461 — `contributions/2026-12-10_degree_resource_calculus/NOTE.md`](../contributions/2026-12-10_degree_resource_calculus/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28237` | **Verifier SHA-256:** `cf0c2f7d14c1d92216f086cb893c13c9d8a4f11fdc8334192e0505c8ee9f3b2b`
- **Verification:** **CLEAN PASS** — `python -W error verify_degree_resource_calculus.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DegreeResourceCalculus.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact resource-calculus suites confirming disjoint course pool separation, credit allowance window gamma=5, and injective course equivalence lifting
- Formalized 20 Init-only Lean 4.36.0 theorems including allowance_credit_window, regroup_pair_total, and exactly_m_credits_sandwich (ALL_ZERO_BAD)
