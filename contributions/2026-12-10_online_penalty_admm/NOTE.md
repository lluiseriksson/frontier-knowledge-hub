# Online Penalty Parameter Adaptation for ADMM: From Convex Theory to Nonconvex AI Workloads (`arXiv:2612.08436`)

- **Cycle:** `#3312` | **Contrib:** `#25897` | **Sweep:** `#28883`
- **Opportunity ID:** `OPP-2026-12-10-28788`
- **Domain:** `Optimization and Control / Machine Learning (math.OC; cs.LG)`
- **Python Verifier (`-W error`):** [`verify_online_penalty_admm.py`](./verify_online_penalty_admm.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=778359c01e4424bdcf49d23de6a7bc6d679046647258b2352ac97e470bfb7257`
- **Lean 4.36.0 Module:** [`OnlinePenaltyAdmm.lean`](./OnlinePenaltyAdmm.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ADMM Lyapunov functional V_0 = 129/160 > 0 (supp:eq:lyap), moving-penalty variation P_K = 7/8 with residual envelope 569/400 (supp:thm:residual, supp:eq:resbound), and primal-dual suboptimality bound -9/32 with normalized merit 1/6.

- Verified 3 exact-Q adaptive ADMM suites confirming Lyapunov positivity 129/160, path-length residual envelope 569/400, and primal-dual bound -9/32
- Formalized 20 Init-only Lean 4.36.0 theorems including lyapunov_term_nonneg, convexity_saddle_diff, and primal_residual_sq_sum (ALL_ZERO_BAD)
