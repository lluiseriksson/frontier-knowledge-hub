# Sweep #28297 — Complex momentum representation for nuclear reactions with complex optical potentials (`arXiv:2612.08875`, Cycle #3171)

- **Date:** 2026-12-10
- **Paper:** *Complex momentum representation for nuclear reactions with complex optical potentials*, `arXiv:2612.08875` (`Nuclear Theory / Nuclear Experiment / Quantum Physics (nucl-th; nucl-ex; quant-ph)`)
- **Contribution:** [#25426 — `contributions/2026-12-10_nuclear_complex_momentum/NOTE.md`](../contributions/2026-12-10_nuclear_complex_momentum/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28202` | **Verifier SHA-256:** `3b88bdd2502c9a67a08c07eb80b39be63c1d6daa3ef2a446f2064157256aaca9`
- **Verification:** **CLEAN PASS** — `python -W error verify_nuclear_complex_momentum.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NuclearComplexMomentum.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q nuclear optical suites confirming Coulomb C^1 matching at r = R_C, surface Woods-Saxon identity 1 - (2*f_s - 1)^2, and negative imaginary expectation
- Formalized 20 Init-only Lean 4.36.0 theorems including woods_saxon_surface_identity, optical_absorptive_nonpos, and orbital_angular_mom_step (ALL_ZERO_BAD)
