# A compartmental radiobiological model of vascular damage and indirect cell death in hypofractionated radiotherapy (`arXiv:2612.10932`)

- **Cycle:** `#2353` | **Contrib:** `#20089` | **Sweep:** `#22140`
- **Opportunity ID:** `OPP-2026-12-09-22170`
- **Domain:** `Compartmental Radiobiology & Hypofractionated Vascular Kinetics (physics.med-ph)`
- **Python Verifier (`-W error`):** [`verify_radiobio_compartment_conservation.py`](./verify_radiobio_compartment_conservation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6959e6856a3612948de6fb3b1fbdf079af0cae45f6440425626bd08e8266b479`
- **Lean 4.36.0 Module:** [`lean/RadiobioCompartmentConservation.lean`](./lean/RadiobioCompartmentConservation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies proliferating/hypoxic/inactive tumor compartment sum conservation N_P + N_H + N_I = N_tot, Michaelis-Menten oxygen saturation, and logistic repopulation symmetry.

- Verified 3 exact-Q tumor compartment conservation, Michaelis-Menten saturation cap, and logistic repopulation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including compartment_sum, mmNum_lt_cap, and logGrowth_symm (ALL_ZERO_BAD)
