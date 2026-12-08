# Sweep #20531 — PILOT: Physically-Informed Line identificatiOn Tool. A physically motivated classifier for metal lines in quasar spectra (`arXiv:2612.11632`, Cycle #2079)

- **Date:** 2026-12-08
- **Paper:** *PILOT: Physically-Informed Line identificatiOn Tool. A physically motivated classifier for metal lines in quasar spectra*, `arXiv:2612.11632` (`Quasar Absorption Spectroscopy & Line Identification (astro-ph.GA)`)
- **Contribution:** [#18745 — `contributions/2026-12-08_pilot_quasar_line_snr_centroid/NOTE.md`](../contributions/2026-12-08_pilot_quasar_line_snr_centroid/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20561` | **Verifier SHA-256:** `5377b22f9a1ad9c0cf00aeb0586589770ef6ee28e6c197f8ce36190bb88f3560`
- **Verification:** **CLEAN PASS** — `python -W error verify_pilot_quasar_line_snr_centroid.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PilotQuasarLineSnrCentroid.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q spectral absorption profiles checking W_r, centroid wavelength bracket [lam_min, lam_max], and SNR^2
- Formalized 20 Init-only Lean 4.36.0 theorems including centroidNum2_lower, centroidNum2_upper, and centroidNum2_shift (ALL_ZERO_BAD)
