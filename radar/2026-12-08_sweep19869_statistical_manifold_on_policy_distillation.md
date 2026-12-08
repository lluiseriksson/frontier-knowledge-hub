# Sweep #19869 — Not All Teachers Are Reachable: A Statistical Manifold View of On-Policy Distillation (`arXiv:2612.11322`, Cycle #1862)

- **Date:** 2026-12-08
- **Paper:** *Not All Teachers Are Reachable: A Statistical Manifold View of On-Policy Distillation*, `arXiv:2612.11322` (`Information Geometry & Distillation (cs.LG)`)
- **Contribution:** [#18373 — `contributions/2026-12-08_statistical_manifold_on_policy_distillation/NOTE.md`](../contributions/2026-12-08_statistical_manifold_on_policy_distillation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19899` | **Verifier SHA-256:** `bb62196e2652430f9068249e350ce0ec92d004022da89273025b66eb7df2f012`
- **Verification:** **CLEAN PASS** — `python -W error verify_statistical_manifold_on_policy_distillation.py` -> `CHECKS=296`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true StatisticalManifoldOnPolicyDistillation.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q departure domination dist >= 2|c_t|, simplex probability floor preservation, chi^2 divergence lam^2 scaling, and exact quadratic maximum 1/4
- Formalized 20 Init-only Lean 4.36.0 theorems for manifold departure domination over curvature, endpoint vanishing, and 4*t*(d-t) <= d^2 concavity bounds (ALL_ZERO_BAD)
