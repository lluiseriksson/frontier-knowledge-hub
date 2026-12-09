# When Momentum Becomes Stale: Avoidable Forgetting in Muon at Language Model Data Switches (`arXiv:2612.10927`)

- **Cycle:** `#2355` | **Contrib:** `#20091` | **Sweep:** `#22142`
- **Opportunity ID:** `OPP-2026-12-09-22172`
- **Domain:** `Muon Optimizer Momentum Staleness & Data-Switch Forgetting (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_muon_stale_momentum_switch.py`](./verify_muon_stale_momentum_switch.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=db667eca9d2aa67c6b689f80c87cf8e2debd05c83f00359900fbfc1bbe189896`
- **Lean 4.36.0 Module:** [`lean/MuonStaleMomentumSwitch.lean`](./lean/MuonStaleMomentumSwitch.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Newton-Schulz odd polynomial p(-z)=-p(z), I50 forgetting excess cancellation, Pareto intervention tradeoff, and geometric momentum contraction.

- Verified 3 exact-Q Newton-Schulz odd quintic, data-switch I50 forgetting excess, and geometric momentum decay bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including oddPolyScaled_pair_cancel, i50_excess_cancels_base, and paretoGain_sum_form (ALL_ZERO_BAD)
