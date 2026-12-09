# Sweep #22150 — Balanced photothermal infrared spectroscopy with thermoresistive silicon nitride membranes (`arXiv:2612.10901`, Cycle #2363)

- **Date:** 2026-12-09
- **Paper:** *Balanced photothermal infrared spectroscopy with thermoresistive silicon nitride membranes*, `arXiv:2612.10901` (`Thermoresistive Photothermal IR Membranes & Wheatstone Bridge Response (physics.ins-det)`)
- **Contribution:** [#20099 — `contributions/2026-12-09_thermoresistive_divider_bound/NOTE.md`](../contributions/2026-12-09_thermoresistive_divider_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22180` | **Verifier SHA-256:** `f62ab12a0c6155dce49cd0fe96f44a4de8a5ad1f9e9ea53854452923b0a0f0fd`
- **Verification:** **CLEAN PASS** — `python -W error verify_thermoresistive_divider_bound.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ThermoresistiveDividerBound.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q thermal divider attenuation, Wheatstone bridge differential response, and radiative linearization gap checks
- Formalized 20 Init-only Lean 4.36.0 theorems including thNum_le_loss_scaled, bridgeNum_pair_cancel, and radDiff_nonneg (ALL_ZERO_BAD)
