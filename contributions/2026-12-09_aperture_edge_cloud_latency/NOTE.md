# Aperture: A Zero-Streaming Edge-Cloud System for Open-World Video Queries (`arXiv:2612.10795`)

- **Cycle:** `#2419` | **Contrib:** `#20545` | **Sweep:** `#22651`
- **Opportunity ID:** `OPP-2026-12-09-22241`
- **Domain:** `Edge-Cloud Video Query Latency SLA & Confidence Routing (cs.NI, cs.CV, cs.MM)`
- **Python Verifier (`-W error`):** [`verify_aperture_edge_cloud_latency.py`](./verify_aperture_edge_cloud_latency.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3b41ee4feabbb238a069ae0aa5fcafa4f7989cdd5bcf57da397a68a9a7abebdc`
- **Lean 4.36.0 Module:** [`lean/ApertureEdgeCloudLatency.lean`](./lean/ApertureEdgeCloudLatency.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies edge-cloud SLA latency budget monotonicity t_el + t_dev + t_up + t_rem <= B and threshold confidence routing bounds.

- Verified 3 exact-Q additive SLA budget selection, threshold routing accuracy envelope, and temperature softmax simplex checks
- Formalized 20 Init-only Lean 4.36.0 theorems including slaSlack_nonneg_of_feasible, routeScore_le_cloud, and routeScore_ge_edge (ALL_ZERO_BAD)
