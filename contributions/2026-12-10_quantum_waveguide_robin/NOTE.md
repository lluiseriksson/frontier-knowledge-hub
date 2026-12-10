# Anderson localization in quantum waveguides via random Robin boundary conditions (`arXiv:2612.08906`)

- **Cycle:** `#3156` | **Contrib:** `#25411` | **Sweep:** `#28282`
- **Opportunity ID:** `OPP-2026-12-10-28187`
- **Domain:** `Spectral Theory / Mathematical Physics / Analysis of PDEs (math.SP; math-ph; math.AP)`
- **Python Verifier (`-W error`):** [`verify_quantum_waveguide_robin.py`](./verify_quantum_waveguide_robin.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9f25cf51c06d96893705bc58c0c546525d514af0244d2fad7537e7ae50e911f4`
- **Lean 4.36.0 Module:** [`QuantumWaveguideRobin.lean`](./QuantumWaveguideRobin.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies discrete waveguide Robin quadratic-form monotonicity eq:intro-finite-form and transverse Poincare lower bound, Lifshitz -d/2 tail exponent eq:lower-lifshitz, and Wegner box-volume scaling thm:Wegner_introduction.

- Verified 3 exact-Q waveguide spectral suites confirming transverse Poincare identity 2*((u1-u0)^2+u1^2)-u0^2 = (2*u1-u0)^2, Robin monotonicity, and Wegner box-volume scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including discrete_poincare_two_layer, robin_form_monotone_coupling, and wegner_energy_window_pos (ALL_ZERO_BAD)
