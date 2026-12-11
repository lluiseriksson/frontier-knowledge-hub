# On-Policy Self Distillation As Automatisation: When and Why Thinking Collapses in Reasoning Models (`arXiv:2612.17319`)

- **Cycle:** `#3471` | **Contrib:** `#27226` | **Sweep:** `#30377`
- **Opportunity ID:** `OPP-2026-12-11-30282`
- **Domain:** `Machine Learning (cs.LG); Artificial Intelligence (cs.AI); Computation and Language (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_opsd_thinking_collapse.py`](./verify_opsd_thinking_collapse.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=813f6518d4032d9bb3b8c44f191990df7bd0ebf5a3f847847dedbced97a20f25`
- **Lean 4.36.0 Module:** [`OpsdThinkingCollapse.lean`](./OpsdThinkingCollapse.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies OPSD information-density bound (C(s) - C(e_k))/C(s) in [0, 1] (eq:ibfs), V-information PVI chain telescoping across reasoning traces (eq:pvi/eq:pvi_reasoning) with zero-PVI automatisation collapse, and token-level log-ratio advantage eq:opsd-adv.

- Verified 3 exact-Q reasoning-collapse suites confirming IBFS normalized info density, PVI reasoning-step telescoping, and OPSD log-probability advantage alignment
- Formalized 20 Init-only Lean 4.36.0 theorems including ibfs_numerator_bounded, pvi_reasoning_telescoping, and entropy_reduction_monotone (ALL_ZERO_BAD)
