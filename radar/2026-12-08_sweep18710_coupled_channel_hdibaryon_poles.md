# Sweep #18710 — Six-Channel Lambda-Lambda -- Xi-N Riemann Sheet Poles & H-Dibaryon Compositeness (`arXiv:2612.09759`, Cycle #1593)

- **Date:** 2026-12-08
- **Paper:** *Pole structure and the emergence of H-like states in coupled-channel Lambda-Lambda -- Xi-N scattering*, `arXiv:2612.09759` (`Theoretical Nuclear & Hadron Physics, Coupled-Channel S-Matrix (hep-ph, nucl-th)`)
- **Contribution:** [#17443 — `contributions/2026-12-08_coupled_channel_hdibaryon_poles/NOTE.md`](../contributions/2026-12-08_coupled_channel_hdibaryon_poles/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18740` | **Lemma ID:** `LEM-2026-12-08-333316952`
- **Verification:** **CLEAN PASS** — python -W error verify_coupled_channel_hdibaryon_poles.py -> CHECKS=22/22, OVERALL: ALL PASS; lean -DwarningAsError=true CoupledChannelHdibaryonPoles.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `b02f6d0b1562909655a588ed43005b19a2da4cae6e883ce813569d2c42ff2582`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q[i] coupled-channel Lippmann-Schwinger T = (1 - C*G)^{-1}*C verification confirming full coupled S-matrix unitarity S^H * S = I and symmetry S^T = S without floating-point error
Exact Model-2 Castillejo-Dalitz-Dyson (CDD) amplitude zero verification at sqrt(s)_CDD = M_0 - g^2 / C^1 and unphysical-sheet imaginary flip G_k -> G_k + 2*i*rho_k
Exact SU(3) 8x8 tensor weight check (36 sym + 28 anti = 64), V_{LL} = (27C^{27} + 8C^{8s} + 5C^1)/40, 5.55 MeV Xi isospin splitting, and Z=0.95 elementariness
