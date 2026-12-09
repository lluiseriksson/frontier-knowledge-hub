# Sweep #22142 — When Momentum Becomes Stale: Avoidable Forgetting in Muon at Language Model Data Switches (`arXiv:2612.10927`, Cycle #2355)

- **Date:** 2026-12-09
- **Paper:** *When Momentum Becomes Stale: Avoidable Forgetting in Muon at Language Model Data Switches*, `arXiv:2612.10927` (`Muon Optimizer Momentum Staleness & Data-Switch Forgetting (cs.LG)`)
- **Contribution:** [#20091 — `contributions/2026-12-09_muon_stale_momentum_switch/NOTE.md`](../contributions/2026-12-09_muon_stale_momentum_switch/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22172` | **Verifier SHA-256:** `db667eca9d2aa67c6b689f80c87cf8e2debd05c83f00359900fbfc1bbe189896`
- **Verification:** **CLEAN PASS** — `python -W error verify_muon_stale_momentum_switch.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MuonStaleMomentumSwitch.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Newton-Schulz odd quintic, data-switch I50 forgetting excess, and geometric momentum decay bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including oddPolyScaled_pair_cancel, i50_excess_cancels_base, and paretoGain_sum_form (ALL_ZERO_BAD)
