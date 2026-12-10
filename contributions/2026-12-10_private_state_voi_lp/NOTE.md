# Releasing One Private State to Decision-Makers with Unknown Utilities (`arXiv:2612.08562`)

- **Cycle:** `#3271` | **Contrib:** `#25856` | **Sweep:** `#28842`
- **Opportunity ID:** `OPP-2026-12-10-28747`
- **Domain:** `Cryptography and Security (cs.CR)`
- **Python Verifier (`-W error`):** [`verify_private_state_voi_lp.py`](./verify_private_state_voi_lp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=14e7b0dc31006b120d4f3927203d26af230863253e2a4ecbee343ab49ad11f4e`
- **Lean 4.36.0 Module:** [`PrivateStateVoiLp.lean`](./PrivateStateVoiLp.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies positive Value of Information VoI = 3/5 >= 0 (eq:voi), exact pattern-release LP weight normalization sum theta_S = 1 - (E - 1)*rho = 2/3 (lem:feasible), and Price of Uncertainty PoU = 1/4 with threshold mechanism weight 1/12 (thm:ordered).

- Verified 3 exact-Q differential-privacy decision suites confirming VoI=3/5, pattern-cost LP normalization 2/3, and PoU threshold bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including pattern_cost_rewrite, feasible_theta_sum_bound, and jensen_max_two_signals (ALL_ZERO_BAD)
