# Sweep #23176 — Analytical maximum growth rates of the Parametric Instabilities of Alfven waves within the CGL model (`arXiv:2612.10643`, Cycle #2500)

- **Date:** 2026-12-09
- **Paper:** *Analytical maximum growth rates of the Parametric Instabilities of Alfven waves within the CGL model*, `arXiv:2612.10643` (`Astrophysical Plasma Physics & CGL Alfven Parametric Instabilities (astro-ph.SR)`)
- **Contribution:** [#21005 — `contributions/2026-12-09_alfven_cgl_parametric_growth/NOTE.md`](../contributions/2026-12-09_alfven_cgl_parametric_growth/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22702` | **Verifier SHA-256:** `5daaa59afc69b2902976d2cee2e51587f6acc15cdb7130573d0e886594b4bfc7`
- **Verification:** **CLEAN PASS** — `python -W error verify_alfven_cgl_parametric_growth.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AlfvenCglParametricGrowth.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q CGL effective sound speed, three-wave resonance matching, and normalized dispersion root checks
- Formalized 20 Init-only Lean 4.36.0 theorems including sideband_gap, cgl_aniso_ge_base, and acoustic_root_vanishes (ALL_ZERO_BAD)
