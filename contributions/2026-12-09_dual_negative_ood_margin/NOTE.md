# DNMPL: Dual-Negative Multimodal Prompt Learning for Few-Shot Out-of-Distribution Detection (`arXiv:2612.10632`)

- **Cycle:** `#2508` | **Contrib:** `#21013` | **Sweep:** `#23184`
- **Opportunity ID:** `OPP-2026-12-09-22710`
- **Domain:** `Multimodal Prompt Learning & Dual-Negative OOD Detection (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_dual_negative_ood_margin.py`](./verify_dual_negative_ood_margin.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=90ba2803ce82f8334866329103f79ab0887c9764c894e1b321a5c86420e15da2`
- **Lean 4.36.0 Module:** [`lean/DualNegativeOodMargin.lean`](./lean/DualNegativeOodMargin.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies dual-negative energy factorization E(x) = E_+(x)/(1+r_v(x)), pairwise log-margin ratio, and batch orthogonality deviation delta_bar.

- Verified 3 exact-Q dual-negative denominator decomposition, pairwise ID/OOD energy ratio factorization, and orthogonality deviation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including id_ood_margin_identity, energy_gap_monotone_left, and prompt_update_step (ALL_ZERO_BAD)
