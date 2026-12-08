# ContactForge: Amortizing Dexterous Skill Learning via a Shared Contact-Centric World Model (`arXiv:2612.11705`)

- **Cycle:** `#2024` | **Contrib:** `#18535` | **Sweep:** `#20031`
- **Opportunity ID:** `OPP-2026-12-08-20061`
- **Domain:** `Dexterous Manipulation & Contact World Models (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_contactforge_dexterous_world_model.py`](./verify_contactforge_dexterous_world_model.py) — `CHECKS=12`, `OVERALL: ALL PASS`, `CERT_SHA256=f26733bbba0ea9d6b0f3bcd11c1568716a5bc6e6e395051e2448858abf345462`
- **Lean 4.36.0 Module:** [`lean/ContactforgeDexterousWorldModel.lean`](./lean/ContactforgeDexterousWorldModel.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies point-to-mesh contact proximity non-negativity and L_inf Lipschitz continuity, lambda_c-monotone horizon loss, and factored p_phys(s', c') probability normalization.

- Verified 12 exact-Q mesh contact proximity zeros, displacement Lipschitz bounds, multi-step world-model losses, and Markov contact factorizations
- Formalized 20 Init-only Lean 4.36.0 theorems including distSq3_nonneg, wmStepLoss_monotone_lam, and contact_factor_sum_one (ALL_ZERO_BAD)
