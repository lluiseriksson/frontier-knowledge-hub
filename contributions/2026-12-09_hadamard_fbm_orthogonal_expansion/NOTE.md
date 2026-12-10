# Orthogonal Expansion of Hadamard Fractional Brownian Motion and Its Continuous-Time Simulation (`arXiv:2612.09912`)

- **Cycle:** `#2779` | **Contrib:** `#22799` | **Sweep:** `#25235`
- **Opportunity ID:** `OPP-2026-12-09-25140`
- **Domain:** `Stochastic Processes & Numerical Analysis, Hadamard Fractional Brownian Motion (math.PR)`
- **Python Verifier (`-W error`):** [`verify_hadamard_fbm_expansion.py`](./verify_hadamard_fbm_expansion.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=62a167c70b9d3b00d676cebabc393bb60e9137279c6a976f50672ee3dd8c152c`
- **Lean 4.36.0 Module:** [`lean/HadamardFBMExpansion.lean`](./lean/HadamardFBMExpansion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies shifted Legendre Gram orthogonality ([1, 1/3, 1/5, 1/7, 1/9]), Gamma-invariant kernel norm-square (9/8), and monotone Volterra Parseval tail (3/143).

- Verified 3 exact-Q suites covering degree-0..4 shifted Legendre orthogonality, alpha-independent kernel norm-square (9/8), and Parseval tail 3/143
- Formalized 20 Init-only Lean 4.36.0 theorems including shiftedLeg2_refl, shiftedLeg2_alt_form, and volterraGap_antitone (ALL_ZERO_BAD)
