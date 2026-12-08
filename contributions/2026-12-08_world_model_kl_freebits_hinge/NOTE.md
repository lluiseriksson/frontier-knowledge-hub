# Learn to Drive, Then Drive to Learn: Re-Querying World-Model Experts for One Closed-Loop Policy (`arXiv:2612.11204`)

- **Cycle:** `#2239` | **Contrib:** `#18905` | **Sweep:** `#20691`
- **Opportunity ID:** `OPP-2026-12-08-20721`
- **Domain:** `World-Model Expert Driving & Free-Bits KL Regularization (cs.RO, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_world_model_kl_freebits_hinge.py`](./verify_world_model_kl_freebits_hinge.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=dc9b5e3e52951b7e9a09115080c0354eb063621188411cc455a2da6e777bd1a6`
- **Lean 4.36.0 Module:** [`lean/WorldModelKlFreebitsHinge.lean`](./lean/WorldModelKlFreebitsHinge.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies free-bits KL clamping loss max(D_KL, kappa) >= max(kappa, 0), shift equivariance, and composite student-loss monotonicity.

- Verified 3 exact-Q world-model regularization tuples confirming free-bits lower-floor activation and weighted student objective dominance
- Formalized 20 Init-only Lean 4.36.0 theorems including klFreeBits_ge_kappa, klFreeBits_shift, and compositeLoss_ge_action (ALL_ZERO_BAD)
