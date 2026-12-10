# Sweep #29860 — Training LLMs to Guide Research by Studying AI Research Papers (`arXiv:2612.15445`, Cycle #3399)

- **Date:** 2026-12-10
- **Paper:** *Training LLMs to Guide Research by Studying AI Research Papers*, `arXiv:2612.15445` (`Artificial Intelligence (cs.AI); Computation and Language (cs.CL); Machine Learning (cs.LG)`)
- **Contribution:** [#26769 — `contributions/2026-12-10_pesto_surrogate_task_rl/NOTE.md`](../contributions/2026-12-10_pesto_surrogate_task_rl/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29765` | **Verifier SHA-256:** `66af1cc3cd80bfce03f5f4e3118355ef528854dafd8d91701487a03b6c451074`
- **Verification:** **CLEAN PASS** — `python -W error verify_pesto_surrogate_task_rl.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PestoSurrogateTaskRl.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q RL-for-research suites confirming convex rubric composite normalization, zero-sum group-relative advantage centering, and Frobenius gating ratio positivity
- Formalized 20 Init-only Lean 4.36.0 theorems including group_advantage_zero_sum_pair, corpus_weights_sum_twenty, and held_out_transfer_gain (ALL_ZERO_BAD)
