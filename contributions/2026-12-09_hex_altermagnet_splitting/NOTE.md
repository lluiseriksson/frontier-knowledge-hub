# Weak ferromagnetism in altermagnets with hexagonal structure (`arXiv:2612.10818`)

- **Cycle:** `#2406` | **Contrib:** `#20532` | **Sweep:** `#22638`
- **Opportunity ID:** `OPP-2026-12-09-22228`
- **Domain:** `Hexagonal Altermagnets & Spin-Orbit Splitting (cond-mat.str-el)`
- **Python Verifier (`-W error`):** [`verify_hex_altermagnet_splitting.py`](./verify_hex_altermagnet_splitting.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=01ea1462674e10e27380991ee3aa290ed22b17c66ab16d981de56daf39ca07a7`
- **Lean 4.36.0 Module:** [`lean/HexAltermagnetSplitting.lean`](./lean/HexAltermagnetSplitting.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies hexagonal d-wave altermagnet modulus identity (2*kx*ky)^2 + (kx^2-ky^2)^2 = (kx^2+ky^2)^2 and inversion-even parity.

- Verified 3 exact-Q isotropic d-wave spin-splitting norm identity, spatial inversion k -> -k parity, and nodal-line vanishing checks
- Formalized 20 Init-only Lean 4.36.0 theorems including inPlaneSq_eq_rad4, inPlaneSq_scale, and gWaveZ_scale (ALL_ZERO_BAD)
