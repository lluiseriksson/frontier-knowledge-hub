# The C^{p'}-regularity conjecture under axial symmetry (`arXiv:2612.09332`)

- **Cycle:** `#3000` | **Contrib:** `#24145` | **Sweep:** `#26791`
- **Opportunity ID:** `OPP-2026-12-10-26696`
- **Domain:** `Analysis of PDEs & Degenerate Elliptic Regularity (math.AP)`
- **Python Verifier (`-W error`):** [`verify_cp_regularity_axial.py`](./verify_cp_regularity_axial.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b3a7fa0ed87af6311fb3b29a6974ef35032e72b57432e7efe8bdc702792ce476`
- **Lean 4.36.0 Module:** [`CpRegularityAxial.lean`](./CpRegularityAxial.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies p-Laplacian Jacobian matrix uniform ellipticity |zeta|^2 <= <A_nu zeta, zeta> <= (p-1)|zeta|^2 eq: ellipticity, axial barrier negativity Phi_beta(tau) < 0 def: Phi, and Holder conjugate exponent 1/p + 1/p' = 1.

- Verified 3 exact-Q suites covering unit-Pythagorean A_nu ellipticity bounds, Phi_beta(tau) negativity across tau in [0,1], and p-dual conjugate identities
- Formalized 20 Init-only Lean 4.36.0 theorems including ellipticity_upper, barrier_tau0_neg, and barrier_tau1_neg (ALL_ZERO_BAD)
