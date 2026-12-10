# Time-Domain Similarity Search on a Reconfigurable CAM with Latch-Based Top-1 and Fixed-Radius Selection (`arXiv:2612.15449`)

- **Cycle:** `#3395` | **Contrib:** `#26765` | **Sweep:** `#29856`
- **Opportunity ID:** `OPP-2026-12-10-29761`
- **Domain:** `Machine Learning (cs.LG); Hardware Architecture (cs.AR)`
- **Python Verifier (`-W error`):** [`verify_time_domain_reconfig_cam.py`](./verify_time_domain_reconfig_cam.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e117ec28e52e0e2cb1f17e3e1fa0fec17eeed6427722e879b616ddaddf2f4b1a`
- **Lean 4.36.0 Module:** [`TimeDomainReconfigCam.lean`](./TimeDomainReconfigCam.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact reconfigurable CAM chunk interconnect gate count TG(16,4) = 53 giving 203/256 (>79%) reduction vs all-to-all (eq:tg), signed random projection variance Var[theta_hat] = theta*(pi - theta)/k peaking strictly at pi/2 (eq:srp), and nested fixed-radius candidate monotonicity S_0 <= S_3 (eq:radius).

- Verified 3 exact-Q hardware similarity-search suites confirming 53 transmission gates vs 256 all-to-all (>79.2% reduction), SRP midpoint variance bound, and fixed-radius latch nesting
- Formalized 20 Init-only Lean 4.36.0 theorems including cam_transmission_gate_savings, srp_variance_midpoint_max, and radius_set_nested_monotone (ALL_ZERO_BAD)
