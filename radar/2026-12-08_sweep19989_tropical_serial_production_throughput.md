# Sweep #19989 — A Transformer that estimates the throughput of serial production lines from the processing-time distribution of each station (`arXiv:2612.11536`, Cycle #1982)

- **Date:** 2026-12-08
- **Paper:** *A Transformer that estimates the throughput of serial production lines from the processing-time distribution of each station*, `arXiv:2612.11536` (`Optimization, Control & Tropical Production Queuing (math.OC)`)
- **Contribution:** [#18493 — `contributions/2026-12-08_tropical_serial_production_throughput/NOTE.md`](../contributions/2026-12-08_tropical_serial_production_throughput/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20019` | **Verifier SHA-256:** `784b4b7d7001931697c595734da285788fc6a7288149416109a958c37ac22c40`
- **Verification:** **CLEAN PASS** — `python -W error verify_tropical_serial_production_throughput.py` -> `CHECKS=90`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TropicalSerialProductionThroughput.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 90 exact-Q serial-line departure trajectories across K=3..5, shift invariance, CONWIP conservation, and normalized throughput y in (0, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems including max2_comm, max2_shift, throughputSlack_nonneg, and bottleneck_makespan_lower (ALL_ZERO_BAD)
