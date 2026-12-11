# Sweep #30942 — Does quantum wave-particle duality relation warrant nonclassicality? (`arXiv:2612.17136`, Cycle #3591)

- **Date:** 2026-12-11
- **Paper:** *Does quantum wave-particle duality relation warrant nonclassicality?*, `arXiv:2612.17136` (`Quantum Physics (quant-ph)`)
- **Contribution:** [#27706 — `contributions/2026-12-11_wave_particle_nonclassicality/NOTE.md`](../contributions/2026-12-11_wave_particle_nonclassicality/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30402` | **Verifier SHA-256:** `675c831ebc97aea7f995442ef2cafe534862e7117d6d4864fce407720e783094`
- **Verification:** **CLEAN PASS** — `python -W error verify_wave_particle_nonclassicality.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WaveParticleNonclassicality.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q quantum-foundations suites confirming exact D^2 + V^2 = 1 complementarity, p^MED >= 1/2 bounds, and strict noncontextual PNC separation
- Formalized 20 Init-only Lean 4.36.0 theorems including balanced_pnc_violation_gap, am_gm_path_product_le_quarter, and quadratic_duality_conservation (ALL_ZERO_BAD)
