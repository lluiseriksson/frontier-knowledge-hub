# Complex momentum representation for nuclear reactions with complex optical potentials (`arXiv:2612.08875`)

- **Cycle:** `#3171` | **Contrib:** `#25426` | **Sweep:** `#28297`
- **Opportunity ID:** `OPP-2026-12-10-28202`
- **Domain:** `Nuclear Theory / Nuclear Experiment / Quantum Physics (nucl-th; nucl-ex; quant-ph)`
- **Python Verifier (`-W error`):** [`verify_nuclear_complex_momentum.py`](./verify_nuclear_complex_momentum.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3b88bdd2502c9a67a08c07eb80b39be63c1d6daa3ef2a446f2064157256aaca9`
- **Lean 4.36.0 Module:** [`NuclearComplexMomentum.lean`](./NuclearComplexMomentum.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies uniform sphere Coulomb C^1 boundary matching and zero external point-subtraction V_tilde == 0 eq:tildeV, Woods-Saxon surface identity 4*f_s*(1 - f_s) <= 1 eq:opt, and absorptive flux negativity.

- Verified 3 exact-Q nuclear optical suites confirming Coulomb C^1 matching at r = R_C, surface Woods-Saxon identity 1 - (2*f_s - 1)^2, and negative imaginary expectation
- Formalized 20 Init-only Lean 4.36.0 theorems including woods_saxon_surface_identity, optical_absorptive_nonpos, and orbital_angular_mom_step (ALL_ZERO_BAD)
