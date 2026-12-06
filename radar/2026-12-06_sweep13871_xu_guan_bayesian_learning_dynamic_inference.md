# Sweep #13871 — Xu-Guan (arXiv:2301.00032 / DeepMind formal-papers-2023): Bayesian Dynamic Inference & Counterexamples (`arXiv:2301.00032`, Cycle #1204)

- **Date:** 2026-12-06
- **Paper:** *Bayesian Learning for Dynamic Inference*, `arXiv:2301.00032` (`cs.LG`)
- **Contribution:** [#12958 — `contributions/2026-12-06_xu_guan_bayesian_learning_dynamic_inference/NOTE.md`](../contributions/2026-12-06_xu_guan_bayesian_learning_dynamic_inference/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13901` | **Lemma ID:** `LEM-2026-12-06-333316563`
- **Verification:** **CLEAN PASS** — verify_xu_guan_bayesian_learning_dynamic_inference.py PASS 1153/1153 + XuGuanBayesianDynamicInference.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `aef3dcaba27ebe73d486abb9d9ccf8d5e011299c496188bdf14c802e7b9d4e01`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact equality of direct joint trajectory loss J(psi) and posterior-weighted tilde_ell loss across all 64 2-round strategies and exact match between Bellman backward DP and exhaustive search over 1024 online history policies.
Confirmed finite Generalized Blackwell equivalence and reproduced both formalization discrepancies flagged in google-deepmind/formal-papers-2023/arxiv/2301.00032: non-attained positive tail loss 1/(1+2^k) and non-stationary kernel impossibility for sqCapLoss with delta_0 vs delta_1.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving the non-stationary round-kernel impossibility theorem, strict monotonicity/non-attainment of positive tail denominators, and backward Bellman monotonicity.
