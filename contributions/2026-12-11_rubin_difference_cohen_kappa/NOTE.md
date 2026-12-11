# Identifying Expert Labelling for Rubin Difference Detectives (`arXiv:2612.17110`)

- **Cycle:** `#3605` | **Contrib:** `#27720` | **Sweep:** `#30956`
- **Opportunity ID:** `OPP-2026-12-11-30416`
- **Domain:** `Instrumentation and Methods for Astrophysics (astro-ph.IM); High Energy Astrophysics (astro-ph.HE)`
- **Python Verifier (`-W error`):** [`verify_rubin_difference_cohen_kappa.py`](./verify_rubin_difference_cohen_kappa.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8d38d3c23c9f670d6185dfb6bf693ba6a99cb11caa6184c529b1f123b80f4b54`
- **Lean 4.36.0 Module:** [`RubinDifferenceCohenKappa.lean`](./RubinDifferenceCohenKappa.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Vera C. Rubin LSST transient alert expert vs volunteer consensus via Cohen's Kappa kappa = (P_o - P_e)/(1 - P_e): exact confusion-matrix marginal balance, AM-GM chance agreement bound P_e <= (sum p_A^2 + sum p_B^2)/2, and LSST >= 10x capacity scaling (>10^6 nightly alerts vs >10^5 expert subjects).

- Verified 3 exact-Q consensus-statistics suites confirming Cohen's Kappa cleared identities, AM-GM marginal agreement cap, and LSST nightly alert capacity ratio
- Formalized 20 Init-only Lean 4.36.0 theorems including marginal_product_am_gm, binary_pe_complement, and cohen_kappa_cleared (ALL_ZERO_BAD)
