# Sweep #27807 — Learning from Team Preferences without Seeing Teammates: Marginal DPO for LLM Teams (`arXiv:2612.08988`, Cycle #3126)

- **Date:** 2026-12-10
- **Paper:** *Learning from Team Preferences without Seeing Teammates: Marginal DPO for LLM Teams*, `arXiv:2612.08988` (`Machine Learning (cs.LG)`)
- **Contribution:** [#25016 — `contributions/2026-12-10_marginal_dpo_teams/NOTE.md`](../contributions/2026-12-10_marginal_dpo_teams/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27712` | **Verifier SHA-256:** `0315292630a11bd3f460e45f2db1e9ef8ffa1ebb16332de8a748f1fea301ed1d`
- **Verification:** **CLEAN PASS** — `python -W error verify_marginal_dpo_teams.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MarginalDpoTeams.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q cooperative-DPO suites confirming pairwise comparison invariance under prompt constants and zero-sum gauges, and coordinate-wise marginal argmax recovery
- Formalized 20 Init-only Lean 4.36.0 theorems including team_prompt_baseline_inv, zero_sum_gauge_shift_inv, and additive_marginal_shift_const (ALL_ZERO_BAD)
