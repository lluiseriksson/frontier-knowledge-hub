# Absence of flat bands for generic periodic tensors (`arXiv:2612.10563`)

- **Cycle:** `#2535` | **Contrib:** `#21425` | **Sweep:** `#23656`
- **Opportunity ID:** `OPP-2026-12-09-23561`
- **Domain:** `Spectral Theory, Periodic Elliptic Tensors & Bloch Flat-Band Absence (math.AP, math.SP)`
- **Python Verifier (`-W error`):** [`verify_periodic_tensor_no_flat_bands.py`](./verify_periodic_tensor_no_flat_bands.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=59ba8805f05ff63bcd73745fee656268a83c6e4cd4ca2ef32f428b0e63121360`
- **Lean 4.36.0 Module:** [`lean/PeriodicTensorNoFlatBands.lean`](./lean/PeriodicTensorNoFlatBands.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies analytic S^1 unit-eigenbranch orthogonality u.u'=0, elliptic form monotonicity under rank-1 perturbations, and Bloch quadratic form shift.

- Verified 3 exact-Q Feynman-Hellmann rational branch, ellipticity preservation, and Bloch spectral shift checks
- Formalized 20 Init-only Lean 4.36.0 theorems including flat_band_perturbation_monotone, ellipticity_gap_pos, and bloch_rayleigh_shift (ALL_ZERO_BAD)
