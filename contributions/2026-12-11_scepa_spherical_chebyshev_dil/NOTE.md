# Learning Without Looking Back: Spherical Prototype Routing and Chebyshev Adaptation for Domain-Incremental Learning (`arXiv:2612.17312`)

- **Cycle:** `#3477` | **Contrib:** `#27232` | **Sweep:** `#30383`
- **Opportunity ID:** `OPP-2026-12-11-30288`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV); Artificial Intelligence (cs.AI); Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_scepa_spherical_chebyshev_dil.py`](./verify_scepa_spherical_chebyshev_dil.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2051c2586bcaed3f8194bd92eedba6b9edcfd6b06f920da09d392f0d4a84d857`
- **Lean 4.36.0 Module:** [`ScepaSphericalChebyshevDil.lean`](./ScepaSphericalChebyshevDil.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ChebyKAN exact recurrences T_2(u) = 2u^2 - 1 & T_3(u) = 4u^3 - 3u with m=0 frozen bias (eq:coeff_lora), linear threshold schedule (eq:threshold) & AT*/FT* metrics (eq:at-ft), and DomainNet/Office-Home/PACS routing & oracle accuracy gains.

- Verified 3 exact-Q continual-learning suites confirming Chebyshev polynomial bounds, linear threshold schedule & AT*/FT* matrix evaluations, and DIL gains
- Formalized 20 Init-only Lean 4.36.0 theorems including chebyshev_t3_recurrence, schedule_endpoint_one, and prototype_dot_upper_cauchy_two (ALL_ZERO_BAD)
