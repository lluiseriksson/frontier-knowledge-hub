# Sweep #20036 — Action Decision Models for Computer Use (`arXiv:2612.11711`, Cycle #2029)

- **Date:** 2026-12-08
- **Paper:** *Action Decision Models for Computer Use*, `arXiv:2612.11711` (`Computer-Use Agents & Equivalence-Class RL Baselines (cs.AI)`)
- **Contribution:** [#18540 — `contributions/2026-12-08_adm_equivalent_action_baseline/NOTE.md`](../contributions/2026-12-08_adm_equivalent_action_baseline/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20066` | **Verifier SHA-256:** `70c791579e55b2ff9aeef3c0c8ff51be070262b94c8370ebe17787e8604b7223`
- **Verification:** **CLEAN PASS** — `python -W error verify_adm_equivalent_action_baseline.py` -> `CHECKS=56`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AdmEquivalentActionBaseline.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 56 exact-Q simplex soft targets, zero-mean equivalence-class advantage expectations across K <= 12, and L-normalized batch weights
- Formalized 20 Init-only Lean 4.36.0 theorems including uniform_equiv_sum_zero, eqBaselineScaled_equiv, and baseline_shift_cancel (ALL_ZERO_BAD)
