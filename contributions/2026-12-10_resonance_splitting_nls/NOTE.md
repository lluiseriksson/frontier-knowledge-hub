# Resonance-preserving frequency-splitting method for the nonlinear Schrödinger equation below H^1 (`arXiv:2612.08771`)

- **Cycle:** `#3208` | **Contrib:** `#25463` | **Sweep:** `#28334`
- **Opportunity ID:** `OPP-2026-12-10-28239`
- **Domain:** `Numerical Analysis (math.NA)`
- **Python Verifier (`-W error`):** [`verify_resonance_splitting_nls.py`](./verify_resonance_splitting_nls.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8d8745a3c219cc0a803bfa4872954fbf135c38a15a1c012f3d0935d9f02834e8`
- **Lean 4.36.0 Module:** [`ResonanceSplittingNls.lean`](./ResonanceSplittingNls.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 4-wave NLS resonance polynomial factorization phi = (k1+k2+k3)^2 + k1^2 - k2^2 - k3^2 = 2*(k1+k2)*(k1+k3) eq:eq001, exponential frequency-splitting identity, and discrete L^2 unitary mass preservation.

- Verified 3 exact-Q dispersive-PDE suites confirming exact 4-wave resonance factorization, splitting identity (x+y-1)+(x-1)(y-1)=xy, and conserved mass 1/2
- Formalized 20 Init-only Lean 4.36.0 theorems including four_wave_nls_resonance_factor, resonance_exponential_splitting, and unitary_rotation_mass_invariant (ALL_ZERO_BAD)
