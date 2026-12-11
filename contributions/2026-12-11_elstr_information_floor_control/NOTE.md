# The Learning Self-Tuning Regulator Revived and Extended for Robot Tasks That Repeat but Not Exactly (`arXiv:2612.15397`)

- **Cycle:** `#3441` | **Contrib:** `#27196` | **Sweep:** `#30347`
- **Opportunity ID:** `OPP-2026-12-11-30252`
- **Domain:** `Systems and Control (eess.SY); Robotics (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_elstr_information_floor_control.py`](./verify_elstr_information_floor_control.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f379ee7681e0981ce8032e785d2012bd1c73af88d5694ef57b31b025e1559cc3`
- **Lean 4.36.0 Module:** [`ElstrInformationFloorControl.lean`](./ElstrInformationFloorControl.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ELSTR positive information floor Y_* = c_min / (1 - (a + b)) = 6/5 sustained under intra-trip excitation while unexcited LSTR decays below 1/2 (eq:kernel_rec), 48-condition & 38-changing-condition benchmark counts (48/48 vs ILC at 240 reps), and CI precision bounds (eq:ci).

- Verified 3 exact-Q LSTR/ELSTR control suites confirming stationary information lower bound 6/5 vs LSTR exponential collapse, 48-condition stats, and CI convex precision bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including elstr_info_floor_preserved, ci_precision_lower_bound, and lstr_decay_monotone (ALL_ZERO_BAD)
