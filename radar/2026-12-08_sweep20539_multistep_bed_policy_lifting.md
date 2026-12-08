# Sweep #20539 — Beyond Terminal Objectives: Bayesian Experimental Design with Multistep Actions & Losses (`arXiv:2612.11654`, Cycle #2087)

- **Date:** 2026-12-08
- **Paper:** *Beyond Terminal Objectives: Bayesian Experimental Design with Multistep Actions & Losses*, `arXiv:2612.11654` (`Bayesian Experimental Design & Multistep Risk (stat.ML, cs.LG)`)
- **Contribution:** [#18753 — `contributions/2026-12-08_multistep_bed_policy_lifting/NOTE.md`](../contributions/2026-12-08_multistep_bed_policy_lifting/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20569` | **Verifier SHA-256:** `5ef73a81e57438036474b1bdcc7f18fce002fc5ce7b643534a0cb72bd745a6e2`
- **Verification:** **CLEAN PASS** — `python -W error verify_multistep_bed_policy_lifting.py` -> `CHECKS=2`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MultistepBedPolicyLifting.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 2 exact-Q 2-step binary experiment decision trees confirming Blackwell risk reduction and policy lifting optimality
- Formalized 20 Init-only Lean 4.36.0 theorems including minRisk2_split_subadd, trajLoss2_scale, and minRisk2_mono (ALL_ZERO_BAD)
