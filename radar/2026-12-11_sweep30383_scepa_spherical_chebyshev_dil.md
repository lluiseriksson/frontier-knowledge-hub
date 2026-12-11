# Sweep #30383 — Learning Without Looking Back: Spherical Prototype Routing and Chebyshev Adaptation for Domain-Incremental Learning (`arXiv:2612.17312`, Cycle #3477)

- **Date:** 2026-12-11
- **Paper:** *Learning Without Looking Back: Spherical Prototype Routing and Chebyshev Adaptation for Domain-Incremental Learning*, `arXiv:2612.17312` (`Computer Vision and Pattern Recognition (cs.CV); Artificial Intelligence (cs.AI); Machine Learning (cs.LG)`)
- **Contribution:** [#27232 — `contributions/2026-12-11_scepa_spherical_chebyshev_dil/NOTE.md`](../contributions/2026-12-11_scepa_spherical_chebyshev_dil/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30288` | **Verifier SHA-256:** `2051c2586bcaed3f8194bd92eedba6b9edcfd6b06f920da09d392f0d4a84d857`
- **Verification:** **CLEAN PASS** — `python -W error verify_scepa_spherical_chebyshev_dil.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ScepaSphericalChebyshevDil.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q continual-learning suites confirming Chebyshev polynomial bounds, linear threshold schedule & AT*/FT* matrix evaluations, and DIL gains
- Formalized 20 Init-only Lean 4.36.0 theorems including chebyshev_t3_recurrence, schedule_endpoint_one, and prototype_dot_upper_cauchy_two (ALL_ZERO_BAD)
