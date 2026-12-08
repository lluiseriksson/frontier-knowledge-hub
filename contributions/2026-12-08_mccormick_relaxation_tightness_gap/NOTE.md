# Relaxation-Aware Artificial Neural Network Training for Deterministic Global Optimization (`arXiv:2612.11610`)

- **Cycle:** `#2104` | **Contrib:** `#18770` | **Sweep:** `#20556`
- **Opportunity ID:** `OPP-2026-12-08-20586`
- **Domain:** `Deterministic Global Optimization & McCormick Envelopes (math.OC)`
- **Python Verifier (`-W error`):** [`verify_mccormick_relaxation_tightness_gap.py`](./verify_mccormick_relaxation_tightness_gap.py) — `CHECKS=17`, `OVERALL: ALL PASS`, `CERT_SHA256=b1c783a92824889da9146411b702e76f9f2f1fc2eb1538bf81b710eb4709a467`
- **Lean 4.36.0 Module:** [`lean/MccormickRelaxationTightnessGap.lean`](./lean/MccormickRelaxationTightnessGap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies bilinear McCormick convex/concave enclosure f^cv(x, y) <= x*y <= f^cc(x, y) and nonnegative mean relaxation tightness gap.

- Verified 17 exact-Q bilinear box grids confirming strict McCormick enclosure and boundary exactness (gap = 0)
- Formalized 20 Init-only Lean 4.36.0 theorems including mcCvx1_le_prod, mcCcv1_ge_prod, and mc_envelope_gap_nonneg (ALL_ZERO_BAD)
