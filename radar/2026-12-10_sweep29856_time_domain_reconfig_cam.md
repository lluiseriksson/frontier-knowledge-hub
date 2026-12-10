# Sweep #29856 — Time-Domain Similarity Search on a Reconfigurable CAM with Latch-Based Top-1 and Fixed-Radius Selection (`arXiv:2612.15449`, Cycle #3395)

- **Date:** 2026-12-10
- **Paper:** *Time-Domain Similarity Search on a Reconfigurable CAM with Latch-Based Top-1 and Fixed-Radius Selection*, `arXiv:2612.15449` (`Machine Learning (cs.LG); Hardware Architecture (cs.AR)`)
- **Contribution:** [#26765 — `contributions/2026-12-10_time_domain_reconfig_cam/NOTE.md`](../contributions/2026-12-10_time_domain_reconfig_cam/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29761` | **Verifier SHA-256:** `e117ec28e52e0e2cb1f17e3e1fa0fec17eeed6427722e879b616ddaddf2f4b1a`
- **Verification:** **CLEAN PASS** — `python -W error verify_time_domain_reconfig_cam.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TimeDomainReconfigCam.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q hardware similarity-search suites confirming 53 transmission gates vs 256 all-to-all (>79.2% reduction), SRP midpoint variance bound, and fixed-radius latch nesting
- Formalized 20 Init-only Lean 4.36.0 theorems including cam_transmission_gate_savings, srp_variance_midpoint_max, and radius_set_nested_monotone (ALL_ZERO_BAD)
