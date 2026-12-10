# Random Group Rerouting in Network-Design Games (`arXiv:2612.09624`)

- **Cycle:** `#2881` | **Contrib:** `#23646` | **Sweep:** `#26227`
- **Opportunity ID:** `OPP-2026-12-10-26132`
- **Domain:** `Algorithmic Game Theory & Discrete Mathematics, Network-Design PoS (cs.GT)`
- **Python Verifier (`-W error`):** [`verify_network_rerouting_harmonic.py`](./verify_network_rerouting_harmonic.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2af14028bf447658246d41de2589558e80c7b087b56448096f19f8f0557b94a9`
- **Lean 4.36.0 Module:** [`NetworkDesignRerouting.lean`](./NetworkDesignRerouting.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies harmonic subadditivity H_{x+y} <= H_x + H_y and tangent bound H_z - H_f <= (z-f)/(f+1), exact telescoping weight transform, and Shapley stability threshold 25/4.

- Verified 3 exact-Q suites covering harmonic potential inequalities across z < 12, weighted telescoping E8 identity, and block-stable threshold ratio 2*H_4/(1 - 1/3) = 25/4
- Formalized 20 Init-only Lean 4.36.0 theorems including harmonic_step_h4_25_12, congestion_upper_bound, and potential_opt_chain (ALL_ZERO_BAD)
