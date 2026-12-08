# The heavy Fermi polaron II: injection and ejection spectroscopy (`arXiv:2612.11477`)

- **Cycle:** `#2124` | **Contrib:** `#18790` | **Sweep:** `#20576`
- **Opportunity ID:** `OPP-2026-12-08-20606`
- **Domain:** `Quantum Gas Spectroscopy & Saturation Transfer (cond-mat.quant-gas)`
- **Python Verifier (`-W error`):** [`verify_fermi_polaron_saturation_correction.py`](./verify_fermi_polaron_saturation_correction.py) — `CHECKS=7`, `OVERALL: ALL PASS`, `CERT_SHA256=93412e004a9a719b65d4085cac7c3ca95bf4c467c5ecf2252bbf1ae319b4c17f`
- **Lean 4.36.0 Module:** [`lean/FermiPolaronSaturationCorrection.lean`](./lean/FermiPolaronSaturationCorrection.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies cleared-power spectroscopic saturation correction alpha_cor^C1 (1 - (alpha/C0)^C1) = alpha^C1 amplification alpha_cor >= alpha >= 0.

- Verified 7 exact-Q saturation-corrected absorption ratios for C1=1 and Pythagorean C1=2 rational triples
- Formalized 20 Init-only Lean 4.36.0 theorems including satDen1_pos, satCor1_ge_a_cleared, and satDen2_factor (ALL_ZERO_BAD)
