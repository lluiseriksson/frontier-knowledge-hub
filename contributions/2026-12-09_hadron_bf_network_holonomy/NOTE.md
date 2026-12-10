# Bound to Move as One: The Network Within the Hadron (`arXiv:2612.09993`)

- **Cycle:** `#2735` | **Contrib:** `#22755` | **Sweep:** `#25191`
- **Opportunity ID:** `OPP-2026-12-09-25096`
- **Domain:** `High Energy Theory & Gauge Networks, BF Strip Holonomy (hep-th, hep-ph)`
- **Python Verifier (`-W error`):** [`verify_hadron_bf_network.py`](./verify_hadron_bf_network.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e571f10fc8025d939ff09315c0c0525472d10f8a3e83cbe2a043374f566ea458`
- **Lean 4.36.0 Module:** [`lean/HadronBFNetworkHolonomy.lean`](./lean/HadronBFNetworkHolonomy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies oriented flux-tube incidence Gauss conservation, closed strip-boundary telescoping, and Ad* SL(2,Q) Casimir invariance (38/9).

- Verified 3 exact-Q suites over directed valence-junction Gauss laws (4 edges), closed strip telescoping (4 segments), and SL(2,Q) Casimir preservation 38/9
- Formalized 20 Init-only Lean 4.36.0 theorems including stripBoundary_closed_loop, edgeNet_closed_loop3, and junction_kirchhoff_balance (ALL_ZERO_BAD)
