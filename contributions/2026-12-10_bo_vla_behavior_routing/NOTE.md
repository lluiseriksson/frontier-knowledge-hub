# BO-VLA: Behavior Routing and Object Grounding for Compositional Generalization in Vision-Language-Action Models (`arXiv:2612.09814`)

- **Cycle:** `#2832` | **Contrib:** `#23222` | **Sweep:** `#25733`
- **Opportunity ID:** `OPP-2026-12-10-25638`
- **Domain:** `Robotics & Compositional VLA Routing, BO-VLA (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_bovla_routing.py`](./verify_bovla_routing.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=832a8ae05c46f2bafcebe74d5f4b81a2458c6ed5b59567be11e302a62c21527e`
- **Lean 4.36.0 Module:** [`BOVLARouting.lean`](./BOVLARouting.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 36x LoRA behavior-expert compression (1,179,648 vs 42,467,328), Cauchy-Schwarz load-balance global minimum L_bal=1 vs skewed 11/8, and gradient norm-clipping <= (1/20)*||g_pat||.

- Verified 3 exact-Q suites covering LoRA behavior-expert counts, exact Lagrange load-balancing inequality, and auxiliary gradient clipping
- Formalized 20 Init-only Lean 4.36.0 theorems including lagrange_two_experts, load_balance_two_ge_square, and gradient_clip_bounded_by_pat (ALL_ZERO_BAD)
