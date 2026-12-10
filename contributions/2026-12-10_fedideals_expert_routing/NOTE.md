# FedIDEALS: Federated Inferred-Domain Expert Routing with Branch-Specific Adaptive Layer-Wise Scaling (`arXiv:2612.09461`)

- **Cycle:** `#2945` | **Contrib:** `#24090` | **Sweep:** `#26736`
- **Opportunity ID:** `OPP-2026-12-10-26641`
- **Domain:** `Federated Learning & Distributed Optimization (cs.LG; cs.DC)`
- **Python Verifier (`-W error`):** [`verify_fedideals_routing.py`](./verify_fedideals_routing.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=09c2819b0a4879b00acdf9fa040c0c20e76372b4ab82a9b3a1204d7e60a21e33`
- **Lean 4.36.0 Module:** [`FedIDEALSExpertRouting.lean`](./FedIDEALSExpertRouting.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies bilinear cluster objective decomposition eq:overall-training-objective, strongly-convex expert/gating local descent lem:expert / lem:gating, and round-budget contraction margins 1 - R*mu*eta under R <= 1/(6*eta*L) thm:fedideals-convergence.

- Verified 3 exact-Q suites covering multi-cluster bilinear error decomposition, strongly-convex 2-step gradient updates, and combined expert-gating decay
- Formalized 20 Init-only Lean 4.36.0 theorems including bilinear_gap_identity, contraction_factor_pos, and grad_step_square_decrease (ALL_ZERO_BAD)
