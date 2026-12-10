# On the Stability of Oscillons in the Presence of Direct Couplings (`arXiv:2612.15438`)

- **Cycle:** `#3405` | **Contrib:** `#26775` | **Sweep:** `#29866`
- **Opportunity ID:** `OPP-2026-12-10-29771`
- **Domain:** `Cosmology and Nongalactic Astrophysics (astro-ph.CO)`
- **Python Verifier (`-W error`):** [`verify_oscillon_direct_coupling_stability.py`](./verify_oscillon_direct_coupling_stability.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=05dad1d7795a6c9b1ca6711d8082d0bc1a8d9eb9375680f75e9b2341c8cc0425`
- **Lean 4.36.0 Module:** [`OscillonDirectCouplingStability.lean`](./OscillonDirectCouplingStability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies E-model oscillon energy fraction f_n(t) = (1/N^3) sum_{rho > n rho_bar} rho/rho_bar boundedness and monotonicity in threshold n (eq:fn), E-model potential V(phi) = V_0*(1 - r)^2 & portal interaction (g^2/2)*phi^2*chi^2 >= 0 (eq:model, eq:Potential-E), and 2x lattice-spacing halving resolution shift.

- Verified 3 exact-Q inflationary-lattice suites confirming f_n monotonicity across thresholds, E-model + portal nonnegativity, and exact 2x physical-to-comoving resolution doubling
- Formalized 20 Init-only Lean 4.36.0 theorems including portal_coupling_nonneg, oscillon_fraction_threshold_monotone, and halving_lattice_doubles_resolution (ALL_ZERO_BAD)
