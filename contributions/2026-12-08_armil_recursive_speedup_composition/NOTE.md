# Armil: Verifiable Recursive Self-Improvement of AI Infrastructure (`arXiv:2612.11567`)

- **Cycle:** `#2055` | **Contrib:** `#18566` | **Sweep:** `#20062`
- **Opportunity ID:** `OPP-2026-12-08-20092`
- **Domain:** `Self-Improving AI Systems & Kernel Scheduling (cs.AI, cs.DC)`
- **Python Verifier (`-W error`):** [`verify_armil_recursive_speedup_composition.py`](./verify_armil_recursive_speedup_composition.py) — `CHECKS=8`, `OVERALL: ALL PASS`, `CERT_SHA256=4214624cf5c0d6225cda99228c0e88ed8ca58ca38d72c2816a51ca6b780d27b8`
- **Lean 4.36.0 Module:** [`lean/ArmilRecursiveSpeedupComposition.lean`](./lean/ArmilRecursiveSpeedupComposition.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies hardware-partitioned kernel latency T_i = 128(H_i+G_i)/N_i, multiplicative speedup telescoping T_0/T_k, and epsilon-clamped RMS scaling denominators >= eps > 0.

- Verified 8 exact-Q multi-stage recursive kernel speedup chains and safe-norm RMS denominator enclosures
- Formalized 20 Init-only Lean 4.36.0 theorems including latencyNum_pos, speedup_improves_margin, and safeFloor_ge_eps (ALL_ZERO_BAD)
