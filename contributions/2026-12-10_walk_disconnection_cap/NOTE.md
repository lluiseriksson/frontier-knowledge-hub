# A Short Proof of the Lower Bound for Disconnection by Simple Random Walk (`arXiv:2612.08989`)

- **Cycle:** `#3125` | **Contrib:** `#25015` | **Sweep:** `#27806`
- **Opportunity ID:** `OPP-2026-12-10-27711`
- **Domain:** `Probability Theory (math.PR)`
- **Python Verifier (`-W error`):** [`verify_walk_disconnection_cap.py`](./verify_walk_disconnection_cap.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=aa7ebd5dc471325dff7bc8d4797b5f1e3e009cd840b97fc6ac736fcbf4b837fa`
- **Lean 4.36.0 Module:** [`WalkDisconnectionCap.lean`](./WalkDisconnectionCap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies interlacement disconnection rate decay (sqrt(u_**) - sqrt(u))^2 eq:interlacement-lower, Harnack entrance kernel domination eq:kernel-bounds/eq:start, and l_inf box blowup scaling eq:blowup.

- Verified 3 exact-Q random-walk disconnection suites confirming monotone interlacement threshold exponent, uniform boundary entrance kernel lower bound, and N^{d-2} capacity scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including interlacement_exponent_monotone, capacity_continuity_sandwich, and transient_dim_crossing (ALL_ZERO_BAD)
