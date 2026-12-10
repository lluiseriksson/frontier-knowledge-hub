# Barrier-Safe Poisson Integrators for Collision Avoidance via Symplectic Realizations (`arXiv:2612.08798`)

- **Cycle:** `#3199` | **Contrib:** `#25454` | **Sweep:** `#28325`
- **Opportunity ID:** `OPP-2026-12-10-28230`
- **Domain:** `Numerical Analysis / Mathematical Physics / Symplectic Geometry (math.NA; math-ph; math.SG)`
- **Python Verifier (`-W error`):** [`verify_barrier_poisson_integrators.py`](./verify_barrier_poisson_integrators.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b2eac6742eedcaa3c4eca7741e30412e0d2db7bdeb990b33cdfcde9d7fc02372`
- **Lean 4.36.0 Module:** [`BarrierPoissonIntegrators.lean`](./BarrierPoissonIntegrators.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies barrier-adapted collar frame B = P_T + b*P_N eq:intro-frame, transverse exterior wedge sign prop:b-poisson, multiplicative Cayley positivity-preserving step eq:intro-multiplicative, and collar band containment.

- Verified 3 exact-Q symplectic-integrator suites confirming exact B*B^{-1}=I, (-1)^{d(d-1)/2} signs, and positive barrier update b_next = 5/14
- Formalized 20 Init-only Lean 4.36.0 theorems including collar_frame_det_positive, cayley_step_positive, and jacobi_identity_cyclic (ALL_ZERO_BAD)
