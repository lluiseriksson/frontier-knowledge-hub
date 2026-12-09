# Sweep #22638 — Weak ferromagnetism in altermagnets with hexagonal structure (`arXiv:2612.10818`, Cycle #2406)

- **Date:** 2026-12-09
- **Paper:** *Weak ferromagnetism in altermagnets with hexagonal structure*, `arXiv:2612.10818` (`Hexagonal Altermagnets & Spin-Orbit Splitting (cond-mat.str-el)`)
- **Contribution:** [#20532 — `contributions/2026-12-09_hex_altermagnet_splitting/NOTE.md`](../contributions/2026-12-09_hex_altermagnet_splitting/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22228` | **Verifier SHA-256:** `01ea1462674e10e27380991ee3aa290ed22b17c66ab16d981de56daf39ca07a7`
- **Verification:** **CLEAN PASS** — `python -W error verify_hex_altermagnet_splitting.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HexAltermagnetSplitting.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q isotropic d-wave spin-splitting norm identity, spatial inversion k -> -k parity, and nodal-line vanishing checks
- Formalized 20 Init-only Lean 4.36.0 theorems including inPlaneSq_eq_rad4, inPlaneSq_scale, and gWaveZ_scale (ALL_ZERO_BAD)
