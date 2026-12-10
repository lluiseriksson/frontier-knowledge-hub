# Training LLMs to Guide Research by Studying AI Research Papers (`arXiv:2612.15445`)

- **Cycle:** `#3399` | **Contrib:** `#26769` | **Sweep:** `#29860`
- **Opportunity ID:** `OPP-2026-12-10-29765`
- **Domain:** `Artificial Intelligence (cs.AI); Computation and Language (cs.CL); Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_pesto_surrogate_task_rl.py`](./verify_pesto_surrogate_task_rl.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=66af1cc3cd80bfce03f5f4e3118355ef528854dafd8d91701487a03b6c451074`
- **Lean 4.36.0 Module:** [`PestoSurrogateTaskRl.lean`](./PestoSurrogateTaskRl.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies PESTO corpus rubric composite weights summing to 20 (eq:corpus-score), exact group-relative advantage zero-sum centering sum_i (R_i - mean) == 0 (eq:group-advantage), and Frobenius-ratio gating metric positivity S_l = ||P_f|| / max(||P_r||, eps) (eq [5]).

- Verified 3 exact-Q RL-for-research suites confirming convex rubric composite normalization, zero-sum group-relative advantage centering, and Frobenius gating ratio positivity
- Formalized 20 Init-only Lean 4.36.0 theorems including group_advantage_zero_sum_pair, corpus_weights_sum_twenty, and held_out_transfer_gain (ALL_ZERO_BAD)
