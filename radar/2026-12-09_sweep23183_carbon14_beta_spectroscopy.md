# Sweep #23183 — One person's background is another's signal: precision beta-spectroscopy with the 14C events of Borexino and JUNO (`arXiv:2612.10633`, Cycle #2507)

- **Date:** 2026-12-09
- **Paper:** *One person's background is another's signal: precision beta-spectroscopy with the 14C events of Borexino and JUNO*, `arXiv:2612.10633` (`Neutrino Scintillator 14C Beta-Spectroscopy & Weak Magnetism (hep-ex, nucl-th)`)
- **Contribution:** [#21012 — `contributions/2026-12-09_carbon14_beta_spectroscopy/NOTE.md`](../contributions/2026-12-09_carbon14_beta_spectroscopy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22709` | **Verifier SHA-256:** `218a58cdd437d2ba4821410dea001f38315543c55bc5569a75d8907547b0d8ae`
- **Verification:** **CLEAN PASS** — `python -W error verify_carbon14_beta_spectroscopy.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Carbon14BetaSpectroscopy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q beta phase-space endpoint, atomic screening energy shift, and spectral shape factor linearity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including screened_le_unscreened, shape_factor_diff_linear, and phase_space_factor_nonneg (ALL_ZERO_BAD)
