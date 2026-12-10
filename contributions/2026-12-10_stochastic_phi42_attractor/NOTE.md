# Random Attractor and Pathwise Structure of the Phi^4_2 Measure for the 2D Conservative Stochastic Cahn-Hilliard Equation (`arXiv:2612.09500`)

- **Cycle:** `#2930` | **Contrib:** `#24075` | **Sweep:** `#26721`
- **Opportunity ID:** `OPP-2026-12-10-26626`
- **Domain:** `Stochastic PDEs & Constructive QFT (math.PR; math.AP)`
- **Python Verifier (`-W error`):** [`verify_phi42_attractor.py`](./verify_phi42_attractor.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=cc647b6dcada366eefd44b106f718232ae0176c7ecf0442374fbc87f092e749a`
- **Lean 4.36.0 Module:** [`StochasticPhi42Attractor.lean`](./StochasticPhi42Attractor.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Wick-Hermite polynomial shift/Appell identities and Gaussian moment cancellations eq:intro-gibbs, quartic potential coercivity completions, and conservative 4th-order discrete Cahn-Hilliard mass invariance eq:intro-spde.

- Verified 3 exact-Q suites covering Wick powers H_2..H_4 shift formulas, quartic square completions >= 1/8 x^4 - C, and zero-sum discrete Cahn-Hilliard drift
- Formalized 20 Init-only Lean 4.36.0 theorems including wick_h2_shift_step, wick_h4_gaussian_expectation_zero, and stencil_as_flux_diff (ALL_ZERO_BAD)
