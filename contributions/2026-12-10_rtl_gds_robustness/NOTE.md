# Reproducible but Not Robust: An Empirical Study of Open-Source RTL-to-GDS Flows (`arXiv:2612.09567`)

- **Cycle:** `#2904` | **Contrib:** `#23669` | **Sweep:** `#26250`
- **Opportunity ID:** `OPP-2026-12-10-26155`
- **Domain:** `Hardware Architecture & Design Automation (cs.AR)`
- **Python Verifier (`-W error`):** [`verify_rtl_gds_robustness.py`](./verify_rtl_gds_robustness.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=40572e2311fcbe7da293ffaa930edaec3a5a817e9d05f9cc301387ebf48738c7`
- **Lean 4.36.0 Module:** [`RtlGdsRobustness.lean`](./RtlGdsRobustness.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies relative QoR perturbation cocycle reciprocity & transitivity Delta_m(i, j), uniform scale invariance, P_95 quantile spread T_m, and multi-seed ensemble gain G_m(N) = 1 - min(Q)/median(Q).

- Verified 3 exact-Q suites covering multiplicative cocycle identities on 5 seeds, exact P_95 ordering invariants under positive rescaling, and G_m(N) in [0, 1)
- Formalized 20 Init-only Lean 4.36.0 theorems including percentile_index_bound, selection_gain_lt_one_cleared, and rel_delta_cocycle_cleared (ALL_ZERO_BAD)
