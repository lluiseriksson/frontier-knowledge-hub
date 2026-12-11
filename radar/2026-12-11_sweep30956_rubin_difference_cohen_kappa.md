# Sweep #30956 — Identifying Expert Labelling for Rubin Difference Detectives (`arXiv:2612.17110`, Cycle #3605)

- **Date:** 2026-12-11
- **Paper:** *Identifying Expert Labelling for Rubin Difference Detectives*, `arXiv:2612.17110` (`Instrumentation and Methods for Astrophysics (astro-ph.IM); High Energy Astrophysics (astro-ph.HE)`)
- **Contribution:** [#27720 — `contributions/2026-12-11_rubin_difference_cohen_kappa/NOTE.md`](../contributions/2026-12-11_rubin_difference_cohen_kappa/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30416` | **Verifier SHA-256:** `8d38d3c23c9f670d6185dfb6bf693ba6a99cb11caa6184c529b1f123b80f4b54`
- **Verification:** **CLEAN PASS** — `python -W error verify_rubin_difference_cohen_kappa.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RubinDifferenceCohenKappa.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q consensus-statistics suites confirming Cohen's Kappa cleared identities, AM-GM marginal agreement cap, and LSST nightly alert capacity ratio
- Formalized 20 Init-only Lean 4.36.0 theorems including marginal_product_am_gm, binary_pe_complement, and cohen_kappa_cleared (ALL_ZERO_BAD)
