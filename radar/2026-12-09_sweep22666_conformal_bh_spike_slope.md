# Sweep #22666 — Massive-particle probes and dark-matter spikes around the conformal regular black holes (`arXiv:2612.10768`, Cycle #2434)

- **Date:** 2026-12-09
- **Paper:** *Massive-particle probes and dark-matter spikes around the conformal regular black holes*, `arXiv:2612.10768` (`Conformal Regular Black Holes & Dark-Matter Spikes (gr-qc)`)
- **Contribution:** [#20560 — `contributions/2026-12-09_conformal_bh_spike_slope/NOTE.md`](../contributions/2026-12-09_conformal_bh_spike_slope/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22256` | **Verifier SHA-256:** `0e1fb7309040d7509965f729aec548aa7a6ad479bb21893ec30cebe4008ee1c2`
- **Verification:** **CLEAN PASS** — `python -W error verify_conformal_bh_spike_slope.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ConformalBhSpikeSlope.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Gondolo-Silk spike slope monotonicity, conformal factor [1, 2] bounds, and horizon radius shrinkage checks
- Formalized 20 Init-only Lean 4.36.0 theorems including spike_excess_over_two, spike_cross_monotone, and conf_le_two (ALL_ZERO_BAD)
