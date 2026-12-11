# Sweep #30921 — Kirchhoff-type elliptic problems with critical growth: existence and asymptotic behavior (`arXiv:2612.17187`, Cycle #3570)

- **Date:** 2026-12-11
- **Paper:** *Kirchhoff-type elliptic problems with critical growth: existence and asymptotic behavior*, `arXiv:2612.17187` (`Analysis of PDEs (math.AP)`)
- **Contribution:** [#27685 — `contributions/2026-12-11_kirchhoff_critical_elliptic_pde/NOTE.md`](../contributions/2026-12-11_kirchhoff_critical_elliptic_pde/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30381` | **Verifier SHA-256:** `ea838aa9add51569a152564ff66f4cbd600df53110ab9236dd8f67adecf08b85`
- **Verification:** **CLEAN PASS** — `python -W error verify_kirchhoff_critical_elliptic_pde.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true KirchhoffCriticalEllipticPde.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q critical-PDE suites confirming 2* = 2 + 4/(N-2), nonlocal exponent threshold gap 2* - 2*(sigma+1) > 0, and Nehari reduction
- Formalized 20 Init-only Lean 4.36.0 theorems including subcritical_sigma_cleared_equivalence, nehari_second_variation_reduction, and sobolev_critical_exponent_cleared (ALL_ZERO_BAD)
