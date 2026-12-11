# Learning Electron Densities for Quantum-Informed Modeling of Biological Systems (`arXiv:2612.17340`)

- **Cycle:** `#3452` | **Contrib:** `#27207` | **Sweep:** `#30358`
- **Opportunity ID:** `OPP-2026-12-11-30263`
- **Domain:** `Chemical Physics (physics.chem-ph); Machine Learning (cs.LG); Biomolecules (q-bio.BM)`
- **Python Verifier (`-W error`):** [`verify_rhover_electron_density.py`](./verify_rhover_electron_density.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=92ff8df3e887b100dd87ae7a5aa733c91defff3ac7d3b0647116ff47ffe85a01`
- **Lean 4.36.0 Module:** [`RhoverElectronDensity.lean`](./RhoverElectronDensity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies RhoVER density+gradient loss L(rho, rho~) + 1/10 L(grad rho, grad rho~) (eq:loss) & Hirshfeld partition-of-unity total-charge conservation, NMAE positive-weight scale invariance (eq:nmae), and quantum/molecular virial kinetic relation 2 T = -sum x_k . F_k.

- Verified 3 exact-Q electron-density suites confirming Hirshfeld total-charge conservation, exact NMAE scale invariance & pseudopotential bounds, and virial energy partitioning
- Formalized 20 Init-only Lean 4.36.0 theorems including hirshfeld_charge_conservation_two, nmae_scale_invariance_cross, and virial_twice_kinetic (ALL_ZERO_BAD)
