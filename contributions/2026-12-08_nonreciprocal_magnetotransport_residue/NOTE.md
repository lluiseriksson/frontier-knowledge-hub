# Quantum geometry of nonreciprocal magnetotransport in static and oscillating magnetic fields (`arXiv:2612.11156`)

- **Cycle:** `#2261` | **Contrib:** `#19197` | **Sweep:** `#21158`
- **Opportunity ID:** `OPP-2026-12-08-21188`
- **Domain:** `Quantum Magnetotransport & Matsubara Diagrammatics (cond-mat.mes-hall, quant-ph)`
- **Python Verifier (`-W error`):** [`verify_nonreciprocal_magnetotransport_residue.py`](./verify_nonreciprocal_magnetotransport_residue.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=64f2fecbb51f49d266abc0dcbb7f45bc5624a72d8ecac9e602a62b2337908e9b`
- **Lean 4.36.0 Module:** [`lean/NonreciprocalMagnetotransportResidue.lean`](./lean/NonreciprocalMagnetotransportResidue.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Matsubara residue antisymmetry sum G0^2 Gr + G0 Gr^2 = 0 and Levi-Civita Bilinear tensor multilinearity in nonlinear magnetotransport.

- Verified 3 exact-Q Green-function Matsubara frequency sectors confirming exact pole-residue cancellation
- Formalized 20 Init-only Lean 4.36.0 theorems including matsuPair_factored, matsuPair_antisym_opposite, and leviAnti_antisym (ALL_ZERO_BAD)
