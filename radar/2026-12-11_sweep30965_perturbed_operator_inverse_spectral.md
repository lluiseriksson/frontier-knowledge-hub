# Sweep #30965 — Uniqueness and two-sided local stability for partial inverse spectral problems of perturbed linear operators (`arXiv:2612.17094`, Cycle #3614)

- **Date:** 2026-12-11
- **Paper:** *Uniqueness and two-sided local stability for partial inverse spectral problems of perturbed linear operators*, `arXiv:2612.17094` (`Spectral Theory (math.SP)`)
- **Contribution:** [#27729 — `contributions/2026-12-11_perturbed_operator_inverse_spectral/NOTE.md`](../contributions/2026-12-11_perturbed_operator_inverse_spectral/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30425` | **Verifier SHA-256:** `a9b56725f4a1597775a4f9e6657ea877d33d0fff4ea48080d8df8f89f507d0fa`
- **Verification:** **CLEAN PASS** — `python -W error verify_perturbed_operator_inverse_spectral.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PerturbedOperatorInverseSpectral.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q spectral-theory suites confirming M < 1/2 across x <= 1/12, exact two-sided eigenvalue stability interval [2/13, 1/2], and contraction 2*pi*eps < 1/6
- Formalized 20 Init-only Lean 4.36.0 theorems including m_less_than_half_cleared, two_sided_stability_ordered, and inverse_spectral_uniqueness_zero (ALL_ZERO_BAD)
