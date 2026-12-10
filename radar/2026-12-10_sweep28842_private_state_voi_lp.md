# Sweep #28842 — Releasing One Private State to Decision-Makers with Unknown Utilities (`arXiv:2612.08562`, Cycle #3271)

- **Date:** 2026-12-10
- **Paper:** *Releasing One Private State to Decision-Makers with Unknown Utilities*, `arXiv:2612.08562` (`Cryptography and Security (cs.CR)`)
- **Contribution:** [#25856 — `contributions/2026-12-10_private_state_voi_lp/NOTE.md`](../contributions/2026-12-10_private_state_voi_lp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28747` | **Verifier SHA-256:** `14e7b0dc31006b120d4f3927203d26af230863253e2a4ecbee343ab49ad11f4e`
- **Verification:** **CLEAN PASS** — `python -W error verify_private_state_voi_lp.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PrivateStateVoiLp.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q differential-privacy decision suites confirming VoI=3/5, pattern-cost LP normalization 2/3, and PoU threshold bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including pattern_cost_rewrite, feasible_theta_sum_bound, and jensen_max_two_signals (ALL_ZERO_BAD)
