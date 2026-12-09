# Two-Dimensional Spectroscopy of Bound States in and out of the Continuum (`arXiv:2612.10788`)

- **Cycle:** `#2423` | **Contrib:** `#20549` | **Sweep:** `#22655`
- **Opportunity ID:** `OPP-2026-12-09-22245`
- **Domain:** `Bound-State-in-Continuum Waveguide Dimer Arrays (physics.optics, quant-ph)`
- **Python Verifier (`-W error`):** [`verify_bic_waveguide_dimer_hopping.py`](./verify_bic_waveguide_dimer_hopping.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d03227314a6ea1f4cb731c2381419382d32cebd035c03d15c839f1e664953ca4`
- **Lean 4.36.0 Module:** [`lean/BicWaveguideDimerHopping.lean`](./lean/BicWaveguideDimerHopping.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies SSH dimer alternating hopping ratio 2k/(2k-1) > 1 decreasing monotonically to 1 and non-Hermitian loss damping bounds.

- Verified 3 exact-Q alternating SSH dimer hopping ratio, non-Hermitian loss decay negativity, and mode coupling checks
- Formalized 20 Init-only Lean 4.36.0 theorems including dimerMargin_one, dimer_ratio_cross_mono, and lossDecay_neg (ALL_ZERO_BAD)
