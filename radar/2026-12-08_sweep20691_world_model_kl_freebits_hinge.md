# Sweep #20691 — Learn to Drive, Then Drive to Learn: Re-Querying World-Model Experts for One Closed-Loop Policy (`arXiv:2612.11204`, Cycle #2239)

- **Date:** 2026-12-08
- **Paper:** *Learn to Drive, Then Drive to Learn: Re-Querying World-Model Experts for One Closed-Loop Policy*, `arXiv:2612.11204` (`World-Model Expert Driving & Free-Bits KL Regularization (cs.RO, cs.LG)`)
- **Contribution:** [#18905 — `contributions/2026-12-08_world_model_kl_freebits_hinge/NOTE.md`](../contributions/2026-12-08_world_model_kl_freebits_hinge/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20721` | **Verifier SHA-256:** `dc9b5e3e52951b7e9a09115080c0354eb063621188411cc455a2da6e777bd1a6`
- **Verification:** **CLEAN PASS** — `python -W error verify_world_model_kl_freebits_hinge.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WorldModelKlFreebitsHinge.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q world-model regularization tuples confirming free-bits lower-floor activation and weighted student objective dominance
- Formalized 20 Init-only Lean 4.36.0 theorems including klFreeBits_ge_kappa, klFreeBits_shift, and compositeLoss_ge_action (ALL_ZERO_BAD)
