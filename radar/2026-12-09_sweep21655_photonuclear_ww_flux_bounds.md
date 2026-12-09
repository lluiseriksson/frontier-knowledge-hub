# Sweep #21655 — Exclusive vector-meson photoproduction in heavy-ion collisions with Sherpa (`arXiv:2612.11036`, Cycle #2313)

- **Date:** 2026-12-09
- **Paper:** *Exclusive vector-meson photoproduction in heavy-ion collisions with Sherpa*, `arXiv:2612.11036` (`Ultraperipheral Collisions & Weizsacker-Williams Flux (hep-ph)`)
- **Contribution:** [#19659 — `contributions/2026-12-09_photonuclear_ww_flux_bounds/NOTE.md`](../contributions/2026-12-09_photonuclear_ww_flux_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21685` | **Verifier SHA-256:** `f3b1f099894b20ac2943a370a65fc4e47da112b1e1c76b474269a4c9be68a41c`
- **Verification:** **CLEAN PASS** — `python -W error verify_photonuclear_ww_flux_bounds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PhotonuclearWwFluxBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q pointlike Weizsacker-Williams flux evaluations confirming x*(1-x) <= 1/4 saturation at x = 1/2
- Formalized 20 Init-only Lean 4.36.0 theorems including wwMaxGap_factored, wwFlux4_le_u_sq, and wwFlux_symm (ALL_ZERO_BAD)
