# Sweep #25234 — Short-range multipolar resolution of London dispersion without empirical damping (`arXiv:2612.09914`, Cycle #2778)

- **Date:** 2026-12-09
- **Paper:** *Short-range multipolar resolution of London dispersion without empirical damping*, `arXiv:2612.09914` (`Quantum Chemistry & Intermolecular Forces, Multipolar Dispersion (physics.chem-ph)`)
- **Contribution:** [#22798 — `contributions/2026-12-09_multipolar_london_dispersion_mp2/NOTE.md`](../contributions/2026-12-09_multipolar_london_dispersion_mp2/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25139` | **Verifier SHA-256:** `fa09e74ec9867a5f33b7b7ce4e1f9f3dd8d3191c4b978532a464a9faac32b932`
- **Verification:** **CLEAN PASS** — `python -W error verify_london_dispersion.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LondonDispersionMultipolar.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering traceless dipole-dipole interaction tensors, MP2 symmetrized spin decomposition (E=-22669/29400), and orbital gap >= 9/5
- Formalized 20 Init-only Lean 4.36.0 theorems including mp2PairSum_decomp, orbGap_pos, and quadPoleTrace_zero_of_norm2 (ALL_ZERO_BAD)
