# Sweep #20576 — The heavy Fermi polaron II: injection and ejection spectroscopy (`arXiv:2612.11477`, Cycle #2124)

- **Date:** 2026-12-08
- **Paper:** *The heavy Fermi polaron II: injection and ejection spectroscopy*, `arXiv:2612.11477` (`Quantum Gas Spectroscopy & Saturation Transfer (cond-mat.quant-gas)`)
- **Contribution:** [#18790 — `contributions/2026-12-08_fermi_polaron_saturation_correction/NOTE.md`](../contributions/2026-12-08_fermi_polaron_saturation_correction/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20606` | **Verifier SHA-256:** `93412e004a9a719b65d4085cac7c3ca95bf4c467c5ecf2252bbf1ae319b4c17f`
- **Verification:** **CLEAN PASS** — `python -W error verify_fermi_polaron_saturation_correction.py` -> `CHECKS=7`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FermiPolaronSaturationCorrection.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 7 exact-Q saturation-corrected absorption ratios for C1=1 and Pythagorean C1=2 rational triples
- Formalized 20 Init-only Lean 4.36.0 theorems including satDen1_pos, satCor1_ge_a_cleared, and satDen2_factor (ALL_ZERO_BAD)
