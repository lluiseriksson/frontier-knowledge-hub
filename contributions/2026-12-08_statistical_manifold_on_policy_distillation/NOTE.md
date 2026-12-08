# Not All Teachers Are Reachable: A Statistical Manifold View of On-Policy Distillation (`arXiv:2612.11322`)

- **Cycle:** `#1862` | **Contrib:** `#18373` | **Sweep:** `#19869`
- **Opportunity ID:** `OPP-2026-12-08-19899`
- **Domain:** `Information Geometry & Distillation (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_statistical_manifold_on_policy_distillation.py`](./verify_statistical_manifold_on_policy_distillation.py) — `CHECKS=296`, `OVERALL: ALL PASS`, `CERT_SHA256=bb62196e2652430f9068249e350ce0ec92d004022da89273025b66eb7df2f012`
- **Lean 4.36.0 Module:** [`lean/StatisticalManifoldOnPolicyDistillation.lean`](./lean/StatisticalManifoldOnPolicyDistillation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Derives manifold departure bound dist(p_lam, M) <= C lam |1-lam| K with C=B+2/p_min^2, trajectory curvature |c_t(lam)| <= (lam|1-lam|/p_min^2) K, and exact KL geometry.

- Verified exact Q departure domination dist >= 2|c_t|, simplex probability floor preservation, chi^2 divergence lam^2 scaling, and exact quadratic maximum 1/4
- Formalized 20 Init-only Lean 4.36.0 theorems for manifold departure domination over curvature, endpoint vanishing, and 4*t*(d-t) <= d^2 concavity bounds (ALL_ZERO_BAD)
