# Local Analyticity and Optimal Statistical Rates for Diffusion Models (`arXiv:2612.10145`)

- **Cycle:** `#2677` | **Contrib:** `#21912` | **Sweep:** `#24243`
- **Opportunity ID:** `OPP-2026-12-09-24148`
- **Domain:** `Statistics Theory & Machine Learning, Diffusion Models (math.ST, cs.LG, stat.ML)`
- **Python Verifier (`-W error`):** [`verify_diffusion_local_analyticity.py`](./verify_diffusion_local_analyticity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5935118c3dd06f034d4bd67de32a33e54a7164622ce0f439df4ab390ebaa9498`
- **Lean 4.36.0 Module:** [`lean/DiffusionLocalAnalyticity.lean`](./lean/DiffusionLocalAnalyticity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Gaussian channel analyticity factor M_d = (1 - 2*c0)^{-d/2}, L^1 smoothing bias L_0*sigma^beta, and symmetric Tweedie score balance.

- Verified 3 exact-Q Gaussian channel moment factors (M_4 = 9/4 at c0=1/6), sigma^beta smoothing bias monotonicity, and origin score symmetry
- Formalized 20 Init-only Lean 4.36.0 theorems including channel_moment_ge_one, bias_monotone_in_sigma, and symmetric_score_zero_at_origin (ALL_ZERO_BAD)
