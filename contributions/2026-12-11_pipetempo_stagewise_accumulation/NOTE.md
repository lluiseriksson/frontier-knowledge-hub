# PipeTempo: Stagewise Accumulation for Asynchronous Pipeline-Parallel Training (`arXiv:2612.17260`)

- **Cycle:** `#3516` | **Contrib:** `#27271` | **Sweep:** `#30422`
- **Opportunity ID:** `OPP-2026-12-11-30327`
- **Domain:** `Machine Learning (cs.LG); Distributed, Parallel, and Cluster Computing (cs.DC)`
- **Python Verifier (`-W error`):** [`verify_pipetempo_stagewise_accumulation.py`](./verify_pipetempo_stagewise_accumulation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4bc6e096cb4b97fcfcab937f4b74c095cc1e2e8855ba8a570f03ca57f4bf71af`
- **Lean 4.36.0 Module:** [`PipeTempoStagewiseAccumulation.lean`](./PipeTempoStagewiseAccumulation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies PipeTempo tight local staleness & buffer bound ceil(delta_s / m_s) = 1 (<= 2 weight buffers per stage, prop:storage) for m_s >= delta_s, tight transfer constant 49/19968 < 1/384 (eq:shared-tuning-transfer), and stagewise momentum/weight convex updates.

- Verified 3 exact-Q pipeline-parallel optimization suites confirming unit staleness & <=2 buffer storage, 49/19968 < 1/384 constant, and convex Muon updates
- Formalized 20 Init-only Lean 4.36.0 theorems including pipetempo_unit_staleness_ceiling, shared_tuning_transfer_bound, and read_version_le_current_update (ALL_ZERO_BAD)
