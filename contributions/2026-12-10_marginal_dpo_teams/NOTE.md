# Learning from Team Preferences without Seeing Teammates: Marginal DPO for LLM Teams (`arXiv:2612.08988`)

- **Cycle:** `#3126` | **Contrib:** `#25016` | **Sweep:** `#27807`
- **Opportunity ID:** `OPP-2026-12-10-27712`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_marginal_dpo_teams.py`](./verify_marginal_dpo_teams.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0315292630a11bd3f460e45f2db1e9ef8ffa1ebb16332de8a748f1fea301ed1d`
- **Lean 4.36.0 Module:** [`MarginalDpoTeams.lean`](./MarginalDpoTeams.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies prompt-baseline & zero-sum teammate gauge invariance lem:unident, additive-reward marginalization target alignment cor:additive, and Bradley-Terry log-ratio factorization lem:factorization.

- Verified 3 exact-Q cooperative-DPO suites confirming pairwise comparison invariance under prompt constants and zero-sum gauges, and coordinate-wise marginal argmax recovery
- Formalized 20 Init-only Lean 4.36.0 theorems including team_prompt_baseline_inv, zero_sum_gauge_shift_inv, and additive_marginal_shift_const (ALL_ZERO_BAD)
