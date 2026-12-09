# Sweep #24243 — Local Analyticity and Optimal Statistical Rates for Diffusion Models (`arXiv:2612.10145`, Cycle #2677)

- **Date:** 2026-12-09
- **Paper:** *Local Analyticity and Optimal Statistical Rates for Diffusion Models*, `arXiv:2612.10145` (`Statistics Theory & Machine Learning, Diffusion Models (math.ST, cs.LG, stat.ML)`)
- **Contribution:** [#21912 — `contributions/2026-12-09_diffusion_local_analyticity/NOTE.md`](../contributions/2026-12-09_diffusion_local_analyticity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24148` | **Verifier SHA-256:** `5935118c3dd06f034d4bd67de32a33e54a7164622ce0f439df4ab390ebaa9498`
- **Verification:** **CLEAN PASS** — `python -W error verify_diffusion_local_analyticity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DiffusionLocalAnalyticity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Gaussian channel moment factors (M_4 = 9/4 at c0=1/6), sigma^beta smoothing bias monotonicity, and origin score symmetry
- Formalized 20 Init-only Lean 4.36.0 theorems including channel_moment_ge_one, bias_monotone_in_sigma, and symmetric_score_zero_at_origin (ALL_ZERO_BAD)
