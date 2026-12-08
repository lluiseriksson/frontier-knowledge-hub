# Sweep #20644 — Precessing thermal jets dilute scattered light in SS 433: IXPE upper limits on core polarisation (`arXiv:2612.11293`, Cycle #2192)

- **Date:** 2026-12-08
- **Paper:** *Precessing thermal jets dilute scattered light in SS 433: IXPE upper limits on core polarisation*, `arXiv:2612.11293` (`X-Ray Polarimetry & Relativistic Microquasar Jets (astro-ph.HE)`)
- **Contribution:** [#18858 — `contributions/2026-12-08_ss433_jet_polarisation_dilution/NOTE.md`](../contributions/2026-12-08_ss433_jet_polarisation_dilution/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20674` | **Verifier SHA-256:** `2ac3b72b027f493b9be62f79628fce79f655cfc270e22f55e2326d4d24222613`
- **Verification:** **CLEAN PASS** — `python -W error verify_ss433_jet_polarisation_dilution.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Ss433JetPolarisationDilution.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Pythagorean EVPA polarization phasor mixtures bounded cleanly by summed uncancelled polarization degree
- Formalized 20 Init-only Lean 4.36.0 theorems including stokesTwoPhasor_aligned_sq, stokesSum_cancel, and dilutedPol_le_max (ALL_ZERO_BAD)
