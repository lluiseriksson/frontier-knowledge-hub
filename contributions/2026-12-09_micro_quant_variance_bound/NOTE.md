# Repurposing Microcontroller Graphics Engines for Deep Learning Inference (`arXiv:2612.10988`)

- **Cycle:** `#2331` | **Contrib:** `#19677` | **Sweep:** `#21673`
- **Opportunity ID:** `OPP-2026-12-09-21703`
- **Domain:** `MCU Graphics Inference & Quantization Variance (cs.AR, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_micro_quant_variance_bound.py`](./verify_micro_quant_variance_bound.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b2e272eb625565de81fe96ae36214b91d3f256a378dcc461d61b76afa59701ba`
- **Lean 4.36.0 Module:** [`lean/MicroQuantVarianceBound.lean`](./lean/MicroQuantVarianceBound.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies uniform rounding noise variance integral_0^1 (e - 1/2)^2 de = 1/12, centered quadratic envelope (2*x - u)^2 <= u^2, and alpha-blending weights.

- Verified 3 exact-Q quantization variance integrals (1/12) and cumulative alpha-blending weights in [0, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems including quantErr2Sq_bound, quantErr2Sq_symm, and blendExcess_eq_prev (ALL_ZERO_BAD)
