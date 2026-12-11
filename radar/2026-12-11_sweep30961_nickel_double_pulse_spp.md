# Sweep #30961 — Tailoring Ultrafast Optothermal and Surface Plasmon Polariton Regimes in Nickel via Double-Pulse Femtosecond Excitation and Neural Surrogate Modelling (`arXiv:2612.17102`, Cycle #3610)

- **Date:** 2026-12-11
- **Paper:** *Tailoring Ultrafast Optothermal and Surface Plasmon Polariton Regimes in Nickel via Double-Pulse Femtosecond Excitation and Neural Surrogate Modelling*, `arXiv:2612.17102` (`Optics (physics.optics); Materials Science (cond-mat.mtrl-sci); Computational Physics (physics.comp-ph)`)
- **Contribution:** [#27725 — `contributions/2026-12-11_nickel_double_pulse_spp/NOTE.md`](../contributions/2026-12-11_nickel_double_pulse_spp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30421` | **Verifier SHA-256:** `f42c1d377e5c14637d602ad0d1f15bf8aa6e96d97fe0c278f9dc279c77a89dfe`
- **Verification:** **CLEAN PASS** — `python -W error verify_nickel_double_pulse_spp.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NickelDoublePulseSpp.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q ultrafast-plasmonics suites confirming fluence window bounds, 8-to-5 surrogate/regime dimensionality, and convex SPP multi-objective scoring
- Formalized 20 Init-only Lean 4.36.0 theorems including normalized_index_bracket, normalized_index_upper, and wavelength_band_span (ALL_ZERO_BAD)
