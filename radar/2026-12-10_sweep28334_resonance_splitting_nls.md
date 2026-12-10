# Sweep #28334 — Resonance-preserving frequency-splitting method for the nonlinear Schrödinger equation below H^1 (`arXiv:2612.08771`, Cycle #3208)

- **Date:** 2026-12-10
- **Paper:** *Resonance-preserving frequency-splitting method for the nonlinear Schrödinger equation below H^1*, `arXiv:2612.08771` (`Numerical Analysis (math.NA)`)
- **Contribution:** [#25463 — `contributions/2026-12-10_resonance_splitting_nls/NOTE.md`](../contributions/2026-12-10_resonance_splitting_nls/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28239` | **Verifier SHA-256:** `8d8745a3c219cc0a803bfa4872954fbf135c38a15a1c012f3d0935d9f02834e8`
- **Verification:** **CLEAN PASS** — `python -W error verify_resonance_splitting_nls.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ResonanceSplittingNls.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q dispersive-PDE suites confirming exact 4-wave resonance factorization, splitting identity (x+y-1)+(x-1)(y-1)=xy, and conserved mass 1/2
- Formalized 20 Init-only Lean 4.36.0 theorems including four_wave_nls_resonance_factor, resonance_exponential_splitting, and unitary_rotation_mass_invariant (ALL_ZERO_BAD)
