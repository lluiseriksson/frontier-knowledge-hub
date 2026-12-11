# Uniqueness and two-sided local stability for partial inverse spectral problems of perturbed linear operators (`arXiv:2612.17094`)

- **Cycle:** `#3614` | **Contrib:** `#27729` | **Sweep:** `#30965`
- **Opportunity ID:** `OPP-2026-12-11-30425`
- **Domain:** `Spectral Theory (math.SP)`
- **Python Verifier (`-W error`):** [`verify_perturbed_operator_inverse_spectral.py`](./verify_perturbed_operator_inverse_spectral.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a9b56725f4a1597775a4f9e6657ea877d33d0fff4ea48080d8df8f89f507d0fa`
- **Lean 4.36.0 Module:** [`PerturbedOperatorInverseSpectral.lean`](./PerturbedOperatorInverseSpectral.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Baskakov-Polyakov similar-operator uniqueness & two-sided stability bounds (eq:polsimcond, eq:polM, eq:polstabcond): cleared proof that M = 6*pi*eps*(1 - 3*pi*eps)/(2 - 9*pi*eps) < 1/2 strictly whenever 12*pi*eps <= 1 (M = 3/10 at x = 1/12, yielding stability denominators 13/10 and 2/5).

- Verified 3 exact-Q spectral-theory suites confirming M < 1/2 across x <= 1/12, exact two-sided eigenvalue stability interval [2/13, 1/2], and contraction 2*pi*eps < 1/6
- Formalized 20 Init-only Lean 4.36.0 theorems including m_less_than_half_cleared, two_sided_stability_ordered, and inverse_spectral_uniqueness_zero (ALL_ZERO_BAD)
