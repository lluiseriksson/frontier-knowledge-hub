# A Transformer that estimates the throughput of serial production lines from the processing-time distribution of each station (`arXiv:2612.11536`)

- **Cycle:** `#1982` | **Contrib:** `#18493` | **Sweep:** `#19989`
- **Opportunity ID:** `OPP-2026-12-08-20019`
- **Domain:** `Optimization, Control & Tropical Production Queuing (math.OC)`
- **Python Verifier (`-W error`):** [`verify_tropical_serial_production_throughput.py`](./verify_tropical_serial_production_throughput.py) — `CHECKS=90`, `OVERALL: ALL PASS`, `CERT_SHA256=784b4b7d7001931697c595734da285788fc6a7288149416109a958c37ac22c40`
- **Lean 4.36.0 Module:** [`lean/TropicalSerialProductionThroughput.lean`](./lean/TropicalSerialProductionThroughput.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes tropical (max,+) BAS/BBS/CONWIP departure recursions Di(n) = max(Si(n)+tau_i(n), D_{i+1}(n-b_i-1)), shift equivariance, and bottleneck bound TH <= r_b.

- Verified 90 exact-Q serial-line departure trajectories across K=3..5, shift invariance, CONWIP conservation, and normalized throughput y in (0, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems including max2_comm, max2_shift, throughputSlack_nonneg, and bottleneck_makespan_lower (ALL_ZERO_BAD)
