# Precessing thermal jets dilute scattered light in SS 433: IXPE upper limits on core polarisation (`arXiv:2612.11293`)

- **Cycle:** `#2192` | **Contrib:** `#18858` | **Sweep:** `#20644`
- **Opportunity ID:** `OPP-2026-12-08-20674`
- **Domain:** `X-Ray Polarimetry & Relativistic Microquasar Jets (astro-ph.HE)`
- **Python Verifier (`-W error`):** [`verify_ss433_jet_polarisation_dilution.py`](./verify_ss433_jet_polarisation_dilution.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2ac3b72b027f493b9be62f79628fce79f655cfc270e22f55e2326d4d24222613`
- **Lean 4.36.0 Module:** [`lean/Ss433JetPolarisationDilution.lean`](./lean/Ss433JetPolarisationDilution.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies coherent Stokes polarization triangle inequality PD <= sum f_i P_i and exact EVPA aligned upper bound equality.

- Verified 3 exact-Q Pythagorean EVPA polarization phasor mixtures bounded cleanly by summed uncancelled polarization degree
- Formalized 20 Init-only Lean 4.36.0 theorems including stokesTwoPhasor_aligned_sq, stokesSum_cancel, and dilutedPol_le_max (ALL_ZERO_BAD)
