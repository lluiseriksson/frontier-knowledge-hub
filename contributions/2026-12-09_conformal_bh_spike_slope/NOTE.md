# Massive-particle probes and dark-matter spikes around the conformal regular black holes (`arXiv:2612.10768`)

- **Cycle:** `#2434` | **Contrib:** `#20560` | **Sweep:** `#22666`
- **Opportunity ID:** `OPP-2026-12-09-22256`
- **Domain:** `Conformal Regular Black Holes & Dark-Matter Spikes (gr-qc)`
- **Python Verifier (`-W error`):** [`verify_conformal_bh_spike_slope.py`](./verify_conformal_bh_spike_slope.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0e1fb7309040d7509965f729aec548aa7a6ad479bb21893ec30cebe4008ee1c2`
- **Lean 4.36.0 Module:** [`lean/ConformalBhSpikeSlope.lean`](./lean/ConformalBhSpikeSlope.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Gondolo-Silk spike slope decomposition gamma_sp = 2 + 1/(4 - gamma), conformal factor [1, 2] enclosure, and horizon shrinkage.

- Verified 3 exact-Q Gondolo-Silk spike slope monotonicity, conformal factor [1, 2] bounds, and horizon radius shrinkage checks
- Formalized 20 Init-only Lean 4.36.0 theorems including spike_excess_over_two, spike_cross_monotone, and conf_le_two (ALL_ZERO_BAD)
