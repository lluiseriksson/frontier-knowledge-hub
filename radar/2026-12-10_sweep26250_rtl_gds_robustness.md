# Sweep #26250 — Reproducible but Not Robust: An Empirical Study of Open-Source RTL-to-GDS Flows (`arXiv:2612.09567`, Cycle #2904)

- **Date:** 2026-12-10
- **Paper:** *Reproducible but Not Robust: An Empirical Study of Open-Source RTL-to-GDS Flows*, `arXiv:2612.09567` (`Hardware Architecture & Design Automation (cs.AR)`)
- **Contribution:** [#23669 — `contributions/2026-12-10_rtl_gds_robustness/NOTE.md`](../contributions/2026-12-10_rtl_gds_robustness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26155` | **Verifier SHA-256:** `40572e2311fcbe7da293ffaa930edaec3a5a817e9d05f9cc301387ebf48738c7`
- **Verification:** **CLEAN PASS** — `python -W error verify_rtl_gds_robustness.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RtlGdsRobustness.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering multiplicative cocycle identities on 5 seeds, exact P_95 ordering invariants under positive rescaling, and G_m(N) in [0, 1)
- Formalized 20 Init-only Lean 4.36.0 theorems including percentile_index_bound, selection_gain_lt_one_cleared, and rel_delta_cocycle_cleared (ALL_ZERO_BAD)
