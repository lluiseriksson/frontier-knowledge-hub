# Sweep #20031 — ContactForge: Amortizing Dexterous Skill Learning via a Shared Contact-Centric World Model (`arXiv:2612.11705`, Cycle #2024)

- **Date:** 2026-12-08
- **Paper:** *ContactForge: Amortizing Dexterous Skill Learning via a Shared Contact-Centric World Model*, `arXiv:2612.11705` (`Dexterous Manipulation & Contact World Models (cs.RO)`)
- **Contribution:** [#18535 — `contributions/2026-12-08_contactforge_dexterous_world_model/NOTE.md`](../contributions/2026-12-08_contactforge_dexterous_world_model/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20061` | **Verifier SHA-256:** `f26733bbba0ea9d6b0f3bcd11c1568716a5bc6e6e395051e2448858abf345462`
- **Verification:** **CLEAN PASS** — `python -W error verify_contactforge_dexterous_world_model.py` -> `CHECKS=12`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ContactforgeDexterousWorldModel.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 12 exact-Q mesh contact proximity zeros, displacement Lipschitz bounds, multi-step world-model losses, and Markov contact factorizations
- Formalized 20 Init-only Lean 4.36.0 theorems including distSq3_nonneg, wmStepLoss_monotone_lam, and contact_factor_sum_one (ALL_ZERO_BAD)
