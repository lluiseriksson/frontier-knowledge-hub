# Quantum dynamics of repeated Gutzwiller projection (`arXiv:2612.17337`)

- **Cycle:** `#3455` | **Contrib:** `#27210` | **Sweep:** `#30361`
- **Opportunity ID:** `OPP-2026-12-11-30266`
- **Domain:** `Strongly Correlated Electrons (cond-mat.str-el); Statistical Mechanics (cond-mat.stat-mech); Quantum Physics (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_gutzwiller_floquet_projection.py`](./verify_gutzwiller_floquet_projection.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9fb9345b6778ecefbd3d2f3e4dde3cd9dafb3a92948d916ee22c3adde61d87ae`
- **Lean 4.36.0 Module:** [`GutzwillerFloquetProjection.lean`](./GutzwillerFloquetProjection.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Floquet projected-gate equivalence M_{1,2} = P^t + cos(4J) P^s = c^2 I + s^2 Sigma (eq:projected-gate / eq:two-site-swap-form) across unit-circle Pythagorean pairs, orthogonal projector algebra & J = {0, pi/8, pi/4} special points, and singlet damping bounds |cos(4J)| <= 1 with 6-state two-fermion single-occupancy projection idempotence.

- Verified 3 exact-Q Gutzwiller-Floquet suites confirming projected-gate = swap decomposition, exponential singlet damping away from J = 0, pi/4, and 4+2=6 projection idempotence
- Formalized 20 Init-only Lean 4.36.0 theorems including projected_gate_identity_coeff_i, triplet_singlet_orthogonal, and singlet_damping_le_one (ALL_ZERO_BAD)
