# Unlocking Native Fine-Grained Controllability for Token-Efficient Reasoning in LLMs and MLLMs (`arXiv:2612.10965`)

- **Cycle:** `#2342` | **Contrib:** `#20078` | **Sweep:** `#22129`
- **Opportunity ID:** `OPP-2026-12-09-22159`
- **Domain:** `Controllable Reasoning-Boundary Attention Heads (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_reasoning_boundary_head_norm.py`](./verify_reasoning_boundary_head_norm.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c2eba5e5f3d94129cfc03334582f51560d9a3320b94c31be6776fda9abe62561`
- **Lean 4.36.0 Module:** [`lean/ReasoningBoundaryHeadNorm.lean`](./lean/ReasoningBoundaryHeadNorm.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies normalized reasoning-boundary head importance p_{l,h} = s_{l,h}/sum s in [0, 1] and logit-suppressed attention mass conservation.

- Verified 3 exact-Q reasoning-boundary attention head distributions confirming zero boundary leakage after suppression
- Formalized 20 Init-only Lean 4.36.0 theorems including attnKept_renorm_ge, headTotal_ge_second, and attnKept_anti_bound (ALL_ZERO_BAD)
