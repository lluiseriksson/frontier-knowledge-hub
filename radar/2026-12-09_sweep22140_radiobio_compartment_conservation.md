# Sweep #22140 — A compartmental radiobiological model of vascular damage and indirect cell death in hypofractionated radiotherapy (`arXiv:2612.10932`, Cycle #2353)

- **Date:** 2026-12-09
- **Paper:** *A compartmental radiobiological model of vascular damage and indirect cell death in hypofractionated radiotherapy*, `arXiv:2612.10932` (`Compartmental Radiobiology & Hypofractionated Vascular Kinetics (physics.med-ph)`)
- **Contribution:** [#20089 — `contributions/2026-12-09_radiobio_compartment_conservation/NOTE.md`](../contributions/2026-12-09_radiobio_compartment_conservation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22170` | **Verifier SHA-256:** `6959e6856a3612948de6fb3b1fbdf079af0cae45f6440425626bd08e8266b479`
- **Verification:** **CLEAN PASS** — `python -W error verify_radiobio_compartment_conservation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RadiobioCompartmentConservation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q tumor compartment conservation, Michaelis-Menten saturation cap, and logistic repopulation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including compartment_sum, mmNum_lt_cap, and logGrowth_symm (ALL_ZERO_BAD)
